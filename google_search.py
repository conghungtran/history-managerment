#!/usr/bin/env python3
"""
Enhanced Google Search Script with Proxy Rotation and Multi-threading
Handles rate limiting and provides robust error handling.
"""

from googlesearch import search
import time
import random
import threading
import queue
import logging
import os


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('search_log.txt'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class ProxyRotator:
    """Simple proxy rotator for the googlesearch library."""

    def __init__(self, proxy_file):
        self.proxies = []
        self.current_index = 0
        self.lock = threading.Lock()
        self.load_proxies(proxy_file)

    def load_proxies(self, proxy_file):
        """Load proxies from file."""
        try:
            with open(proxy_file, 'r', encoding='utf-8') as file:
                for line in file:
                    line = line.strip()
                    if line and ':' in line:
                        parts = line.split(':')
                        if len(parts) >= 2:
                            ip, port = parts[0], parts[1]
                            username = parts[2] if len(parts) > 2 else None
                            password = parts[3] if len(parts) > 3 else None

                            if username and password:
                                proxy_url = f"http://{username}:{password}@{ip}:{port}"
                            else:
                                proxy_url = f"http://{ip}:{port}"

                            self.proxies.append(proxy_url)

            logger.info(f"Loaded {len(self.proxies)} proxies from {proxy_file}")
        except Exception as e:
            logger.error(f"Error loading proxies: {e}")

    def get_next_proxy(self):
        """Get the next proxy in rotation."""
        with self.lock:
            if not self.proxies:
                return None
            proxy = self.proxies[self.current_index % len(self.proxies)]
            self.current_index += 1
            return proxy

def set_proxy_environment(proxy_url):
    """Set proxy environment variables for requests."""
    if proxy_url:
        os.environ['HTTP_PROXY'] = proxy_url
        os.environ['HTTPS_PROXY'] = proxy_url
    else:
        # Clear proxy settings
        os.environ.pop('HTTP_PROXY', None)
        os.environ.pop('HTTPS_PROXY', None)

def search_with_retries(keyword, num_results=5, max_retries=3, proxy_rotator=None):
    """Search with retry logic and proxy rotation."""

    for attempt in range(max_retries):
        try:
            # Set proxy for this attempt
            if proxy_rotator:
                proxy = proxy_rotator.get_next_proxy()
                set_proxy_environment(proxy)
                if proxy:
                    logger.info(f"Attempt {attempt + 1} for '{keyword}' using proxy: {proxy.split('@')[-1] if '@' in proxy else proxy}")

            # Perform search with the googlesearch library
            urls = []
            search_results = search(keyword, num_results=num_results, sleep_interval=random.uniform(2, 5))

            for url in search_results:
                urls.append(url)
                if len(urls) >= num_results:
                    break

            if urls:
                logger.info(f"Successfully found {len(urls)} URLs for '{keyword}'")
                return urls

        except Exception as e:
            error_msg = str(e).lower()

            if "429" in error_msg or "too many requests" in error_msg:
                wait_time = (2 ** attempt) * random.uniform(1, 3)
                logger.warning(f"Rate limited for '{keyword}', waiting {wait_time:.1f}s before retry {attempt + 1}")
                time.sleep(wait_time)
            elif "blocked" in error_msg or "captcha" in error_msg:
                logger.warning(f"Blocked/CAPTCHA for '{keyword}', trying different proxy")
                time.sleep(random.uniform(5, 10))
            else:
                logger.error(f"Search error for '{keyword}' (attempt {attempt + 1}): {e}")
                time.sleep(random.uniform(1, 3))

    logger.warning(f"Failed to get results for keyword after {max_retries} attempts: {keyword}")
    return []

def read_keywords_from_file(filename):
    """Read keywords from a text file, one keyword per line."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            keywords = [line.strip() for line in file if line.strip()]
        return keywords
    except FileNotFoundError:
        logger.error(f"File '{filename}' not found.")
        return []
    except Exception as e:
        logger.error(f"Error reading file '{filename}': {e}")
        return []

def worker_function(keyword_queue, results_dict, results_lock, proxy_rotator, num_results, output_filename):
    """Worker function for processing keywords in threads."""
    while True:
        try:
            keyword = keyword_queue.get(timeout=1)
            if keyword is None:  # Sentinel to stop
                break

            logger.info(f"Processing: {keyword}")

            # Search with retries and proxy rotation
            urls = search_with_retries(keyword, num_results, proxy_rotator=proxy_rotator)

            # Store results thread-safely
            with results_lock:
                results_dict[keyword] = urls

            # Save result immediately to prevent data loss
            save_result_immediately(keyword, urls, output_filename, results_lock)

            # Add delay between searches (increased for better success rate)
            time.sleep(random.uniform(15, 25))

            keyword_queue.task_done()

        except queue.Empty:
            continue
        except Exception as e:
            logger.error(f"Worker error: {e}")
            try:
                keyword_queue.task_done()
            except:
                pass

def save_results_to_file(results, output_filename, results_lock, append_mode=False):
    """Save search results to output file in the specified format."""
    try:
        with results_lock:
            mode = 'a' if append_mode else 'w'
            with open(output_filename, mode, encoding='utf-8') as file:
                for keyword, urls in results.items():
                    if urls:
                        line = keyword + '|' + '|'.join(urls) + '\n'
                        file.write(line)
                    else:
                        file.write(keyword + '|\n')
        logger.info(f"Results {'appended to' if append_mode else 'saved to'} '{output_filename}'")
    except Exception as e:
        logger.error(f"Error saving results to file: {e}")

def save_result_immediately(keyword, urls, output_filename, results_lock):
    """Save single result immediately to avoid data loss."""
    try:
        with results_lock:
            with open(output_filename, 'a', encoding='utf-8') as file:
                if urls:
                    line = keyword + '|' + '|'.join(urls) + '\n'
                    file.write(line)
                else:
                    file.write(keyword + '|\n')
                file.flush()  # Ensure data is written immediately
    except Exception as e:
        logger.error(f"Error saving result immediately: {e}")

def main():
    # Configuration
    input_filename = 'keyword.txt'
    proxy_filename = 'proxy.txt'
    output_filename = 'search_results.txt'
    num_results_per_keyword = 5
    num_threads = 1  # Single thread for better success rate
    test_mode = False  # Set to True to test with only first 5 keywords

    logger.info("Starting Enhanced Google Search with Proxy Rotation and Multi-threading")

    # Read keywords
    keywords = read_keywords_from_file(input_filename)
    if not keywords:
        logger.error("No keywords found. Please check 'keyword.txt'")
        return

    # Apply test mode
    if test_mode:
        keywords = keywords[:5]
        logger.info(f"TEST MODE: Processing only first {len(keywords)} keywords")

    logger.info(f"Found {len(keywords)} keywords to process")

    # Initialize proxy rotator
    proxy_rotator = ProxyRotator(proxy_filename)
    if not proxy_rotator.proxies:
        logger.warning("No proxies loaded - searches will be performed without proxies")
        proxy_rotator = None

    # Thread-safe data structures
    keyword_queue = queue.Queue()
    results_dict = {}
    results_lock = threading.Lock()

    # Add keywords to queue
    for keyword in keywords:
        keyword_queue.put(keyword)

    # Clear output file at start
    with open(output_filename, 'w', encoding='utf-8') as f:
        pass  # Create empty file

    # Start worker threads
    threads = []
    for i in range(num_threads):
        thread = threading.Thread(
            target=worker_function,
            args=(keyword_queue, results_dict, results_lock, proxy_rotator, num_results_per_keyword, output_filename)
        )
        thread.daemon = True
        thread.start()
        threads.append(thread)
        logger.info(f"Started worker thread {i + 1}")

    # Monitor progress
    total_keywords = len(keywords)
    last_completed = 0

    try:
        while True:
            with results_lock:
                completed = len(results_dict)

            if completed >= total_keywords:
                break

            if completed != last_completed:
                logger.info(f"Progress: {completed}/{total_keywords} keywords processed")
                last_completed = completed

            time.sleep(30)

    except KeyboardInterrupt:
        logger.info("Received interrupt signal, stopping gracefully...")

    # Stop worker threads
    for _ in range(num_threads):
        keyword_queue.put(None)

    # Wait for threads to complete
    for thread in threads:
        thread.join(timeout=5)

    # Save results
    save_results_to_file(results_dict, output_filename, results_lock)

    # Final statistics
    with results_lock:
        successful_searches = sum(1 for urls in results_dict.values() if urls)
        total_urls = sum(len(urls) for urls in results_dict.values())

    logger.info(f"\nSearch completed!")
    logger.info(f"Keywords processed: {len(results_dict)}")
    logger.info(f"Successful searches: {successful_searches}")
    logger.info(f"Total URLs found: {total_urls}")
    logger.info(f"Results saved to '{output_filename}'")

if __name__ == "__main__":
    main()
