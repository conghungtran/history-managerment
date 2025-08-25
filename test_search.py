#!/usr/bin/env python3
"""
Simple test script to verify the enhanced Google search functionality.
This script tests with a small set of keywords to ensure everything works.
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from google_search import main, logger

def create_test_keywords():
    """Create a small test keyword file."""
    test_keywords = [
        "Python programming",
        "Machine learning basics",
        "Web scraping tutorial"
    ]
    
    with open('test_keywords.txt', 'w', encoding='utf-8') as f:
        for keyword in test_keywords:
            f.write(keyword + '\n')
    
    logger.info(f"Created test_keywords.txt with {len(test_keywords)} keywords")

def run_test():
    """Run the test with modified configuration."""
    # Create test keywords
    create_test_keywords()
    
    # Modify the main function to use test keywords
    import google_search
    
    # Temporarily modify the configuration
    original_main = google_search.main
    
    def test_main():
        # Configuration for testing
        input_filename = 'test_keywords.txt'
        proxy_filename = 'proxy.txt'
        output_filename = 'test_results.txt'
        num_results_per_keyword = 3  # Fewer results for testing
        num_threads = 2  # Fewer threads for testing
        
        logger.info("Starting TEST MODE - Enhanced Google search with proxy rotation")
        
        # Read keywords from file
        keywords = google_search.read_keywords_from_file(input_filename)
        
        if not keywords:
            logger.error("No test keywords found.")
            return
        
        logger.info(f"Found {len(keywords)} test keywords to search.")
        
        # Initialize proxy manager
        proxy_manager = google_search.ProxyManager(proxy_filename)
        if not proxy_manager.proxies:
            logger.warning("No proxies loaded - will attempt searches without proxies")
        
        # Initialize searcher
        searcher = google_search.GoogleSearcher(proxy_manager)
        
        # Process keywords sequentially for testing
        results = {}
        for i, keyword in enumerate(keywords, 1):
            logger.info(f"Testing keyword {i}/{len(keywords)}: {keyword}")
            urls = google_search.search_keyword_with_proxy(
                searcher, proxy_manager, keyword, num_results_per_keyword
            )
            results[keyword] = urls
            
            if i < len(keywords):  # Add delay between searches
                import time
                time.sleep(5)
        
        # Save results
        import threading
        results_lock = threading.Lock()
        google_search.save_results_to_file(results, output_filename, results_lock)
        
        # Show results
        successful = sum(1 for urls in results.values() if urls)
        total_urls = sum(len(urls) for urls in results.values())
        
        logger.info(f"\nTest completed!")
        logger.info(f"Keywords processed: {len(results)}")
        logger.info(f"Successful searches: {successful}")
        logger.info(f"Total URLs found: {total_urls}")
        logger.info(f"Results saved to '{output_filename}'")
        
        return results
    
    # Run the test
    return test_main()

if __name__ == "__main__":
    try:
        results = run_test()
        print("\nTest completed successfully!")
        
        # Show a sample of results
        if results:
            print("\nSample results:")
            for keyword, urls in list(results.items())[:2]:  # Show first 2 results
                print(f"\nKeyword: {keyword}")
                print(f"URLs found: {len(urls)}")
                for i, url in enumerate(urls[:3], 1):  # Show first 3 URLs
                    print(f"  {i}. {url}")
                    
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
    except Exception as e:
        print(f"Test failed with error: {e}")
        import traceback
        traceback.print_exc()
