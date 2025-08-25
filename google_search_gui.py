#!/usr/bin/env python3
"""
GUI Application for Enhanced Google Search with Proxy Rotation
Simple interface with progress bar and configurable settings
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import queue
import time
import os
import random
from google_search import (
    ProxyRotator, search_with_retries,
    save_results_to_file, logger
)

class GoogleSearchGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Enhanced Google Search Tool")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Variables
        self.is_running = False
        self.search_thread = None
        self.results_dict = {}
        self.results_lock = threading.Lock()
        self.log_queue = queue.Queue()

        # Progress tracking
        self.total_keywords = 0
        self.processed_count = 0
        self.successful_count = 0
        self.failed_count = 0
        self.file_write_lock = threading.Lock()
        
        # Create GUI elements
        self.create_widgets()
        
        # Start log monitoring
        self.monitor_logs()
    
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Configuration Section
        config_frame = ttk.LabelFrame(main_frame, text="Configuration", padding="10")
        config_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        config_frame.columnconfigure(1, weight=1)
        
        # File paths
        ttk.Label(config_frame, text="Keywords File:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.keywords_file = tk.StringVar(value="keyword.txt")
        ttk.Entry(config_frame, textvariable=self.keywords_file, width=50).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 5), pady=2)
        ttk.Button(config_frame, text="Browse", command=self.browse_keywords_file).grid(row=0, column=2, padx=(5, 0), pady=2)
        
        ttk.Label(config_frame, text="Proxy File:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.proxy_file = tk.StringVar(value="proxy.txt")
        ttk.Entry(config_frame, textvariable=self.proxy_file, width=50).grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 5), pady=2)
        ttk.Button(config_frame, text="Browse", command=self.browse_proxy_file).grid(row=1, column=2, padx=(5, 0), pady=2)
        
        ttk.Label(config_frame, text="Output File:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.output_file = tk.StringVar(value="search_results.txt")
        ttk.Entry(config_frame, textvariable=self.output_file, width=50).grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(5, 5), pady=2)
        ttk.Button(config_frame, text="Browse", command=self.browse_output_file).grid(row=2, column=2, padx=(5, 0), pady=2)
        
        # Settings
        settings_frame = ttk.Frame(config_frame)
        settings_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Label(settings_frame, text="Threads:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.num_threads = tk.IntVar(value=2)
        thread_spinbox = ttk.Spinbox(settings_frame, from_=1, to=10, width=10, textvariable=self.num_threads)
        thread_spinbox.grid(row=0, column=1, sticky=tk.W, padx=(0, 20))
        
        ttk.Label(settings_frame, text="Results per keyword:").grid(row=0, column=2, sticky=tk.W, padx=(0, 10))
        self.num_results = tk.IntVar(value=5)
        results_spinbox = ttk.Spinbox(settings_frame, from_=1, to=20, width=10, textvariable=self.num_results)
        results_spinbox.grid(row=0, column=3, sticky=tk.W, padx=(0, 20))

        # Sleep time configuration
        ttk.Label(settings_frame, text="Sleep time (seconds):").grid(row=0, column=4, sticky=tk.W, padx=(0, 10))
        self.sleep_min = tk.IntVar(value=8)
        self.sleep_max = tk.IntVar(value=15)

        # Min sleep time
        ttk.Label(settings_frame, text="Min:").grid(row=0, column=5, sticky=tk.W, padx=(0, 5))
        min_sleep_spinbox = ttk.Spinbox(settings_frame, from_=1, to=60, width=8, textvariable=self.sleep_min)
        min_sleep_spinbox.grid(row=0, column=6, sticky=tk.W, padx=(0, 10))

        # Max sleep time
        ttk.Label(settings_frame, text="Max:").grid(row=0, column=7, sticky=tk.W, padx=(0, 5))
        max_sleep_spinbox = ttk.Spinbox(settings_frame, from_=1, to=60, width=8, textvariable=self.sleep_max)
        max_sleep_spinbox.grid(row=0, column=8, sticky=tk.W, padx=(0, 20))

        # Test mode checkbox (moved to second row)
        self.test_mode = tk.BooleanVar(value=True)
        ttk.Checkbutton(settings_frame, text="Test Mode (first 5 keywords only)",
                       variable=self.test_mode).grid(row=1, column=0, columnspan=4, sticky=tk.W, pady=(10, 0))
        
        # Progress Section
        progress_frame = ttk.LabelFrame(main_frame, text="Progress", padding="10")
        progress_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Status labels
        status_frame = ttk.Frame(progress_frame)
        status_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))
        status_frame.columnconfigure(0, weight=1)
        status_frame.columnconfigure(1, weight=1)
        status_frame.columnconfigure(2, weight=1)
        status_frame.columnconfigure(3, weight=1)
        
        self.status_label = ttk.Label(status_frame, text="Ready")
        self.status_label.grid(row=0, column=0, sticky=tk.W)
        
        self.progress_label = ttk.Label(status_frame, text="0/0 keywords processed")
        self.progress_label.grid(row=0, column=1, sticky=tk.W)

        self.success_label = ttk.Label(status_frame, text="0 successful")
        self.success_label.grid(row=0, column=2, sticky=tk.W)

        self.failed_label = ttk.Label(status_frame, text="0 failed")
        self.failed_label.grid(row=0, column=3, sticky=tk.W)
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=(0, 10))
        
        self.start_button = ttk.Button(button_frame, text="Start Search", command=self.start_search)
        self.start_button.grid(row=0, column=0, padx=(0, 10))
        
        self.stop_button = ttk.Button(button_frame, text="Stop Search", command=self.stop_search, state=tk.DISABLED)
        self.stop_button.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Button(button_frame, text="Clear Log", command=self.clear_log).grid(row=0, column=2, padx=(0, 10))
        ttk.Button(button_frame, text="Open Results", command=self.open_results).grid(row=0, column=3)
        
        # Log Section
        log_frame = ttk.LabelFrame(main_frame, text="Log", padding="10")
        log_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 0))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # Log text area
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def browse_keywords_file(self):
        filename = filedialog.askopenfilename(
            title="Select Keywords File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.keywords_file.set(filename)
    
    def browse_proxy_file(self):
        filename = filedialog.askopenfilename(
            title="Select Proxy File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.proxy_file.set(filename)
    
    def browse_output_file(self):
        filename = filedialog.asksaveasfilename(
            title="Select Output File",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.output_file.set(filename)
    
    def log_message(self, message):
        """Add message to log queue for thread-safe logging"""
        self.log_queue.put(message)
    
    def monitor_logs(self):
        """Monitor log queue and update GUI"""
        try:
            while True:
                message = self.log_queue.get_nowait()
                self.log_text.insert(tk.END, f"{time.strftime('%H:%M:%S')} - {message}\n")
                self.log_text.see(tk.END)
        except queue.Empty:
            pass
        
        # Schedule next check
        self.root.after(100, self.monitor_logs)
    
    def clear_log(self):
        self.log_text.delete(1.0, tk.END)

    def write_result_immediately(self, keyword, urls, output_file):
        """Write search result immediately to file (thread-safe)"""
        try:
            with self.file_write_lock:
                with open(output_file, 'a', encoding='utf-8') as f:
                    if urls:
                        line = keyword + '|' + '|'.join(urls) + '\n'
                        f.write(line)
                        f.flush()  # Ensure immediate write to disk
                        self.log_message(f"✅ Saved {len(urls)} URLs for: {keyword[:50]}...")
                    else:
                        # Write failed keyword as empty line
                        line = keyword + '|\n'
                        f.write(line)
                        f.flush()
                        self.log_message(f"❌ No results for: {keyword[:50]}...")
        except Exception as e:
            self.log_message(f"❌ Error writing to file: {e}")

    def reset_progress_counters(self):
        """Reset all progress counters"""
        self.total_keywords = 0
        self.processed_count = 0
        self.successful_count = 0
        self.failed_count = 0
        self.progress_var.set(0)
        self.progress_label.config(text="0/0 keywords processed (0.0%)")
        self.success_label.config(text="0 successful")
        self.failed_label.config(text="0 failed")

    def read_keywords_from_file(self, filename):
        """Read keywords from file with filtering for lines containing '***'"""
        try:
            all_lines = []
            filtered_keywords = []
            filtered_count = 0

            with open(filename, 'r', encoding='utf-8') as file:
                for line_num, line in enumerate(file, 1):
                    original_line = line.strip()
                    if not original_line:  # Skip empty lines
                        continue

                    all_lines.append(original_line)

                    # Check if line contains "***" anywhere
                    if "***" in original_line:
                        filtered_count += 1
                        self.log_message(f"🚫 Filtered line {line_num}: {original_line[:60]}...")
                    else:
                        filtered_keywords.append(original_line)

            # Log filtering results
            if filtered_count > 0:
                self.log_message(f"📋 Total lines read: {len(all_lines)}")
                self.log_message(f"🚫 Filtered out {filtered_count} keywords containing '***'")
                self.log_message(f"✅ Active keywords: {len(filtered_keywords)}")
            else:
                self.log_message(f"📋 Read {len(filtered_keywords)} keywords (no filtering needed)")

            return filtered_keywords

        except FileNotFoundError:
            self.log_message(f"❌ File '{filename}' not found.")
            return []
        except Exception as e:
            self.log_message(f"❌ Error reading file '{filename}': {e}")
            return []
    
    def open_results(self):
        output_file = self.output_file.get()
        if os.path.exists(output_file):
            os.startfile(output_file)  # Windows
        else:
            messagebox.showwarning("File Not Found", f"Results file '{output_file}' not found.")
    
    def update_progress(self, completed, total, successful, failed):
        """Update progress bar and labels"""
        if total > 0:
            progress = (completed / total) * 100
            self.progress_var.set(progress)
            self.progress_label.config(text=f"{completed}/{total} keywords processed ({progress:.1f}%)")
            self.success_label.config(text=f"{successful} successful")
            self.failed_label.config(text=f"{failed} failed")
    
    def start_search(self):
        if self.is_running:
            return
        
        # Validate inputs
        if not os.path.exists(self.keywords_file.get()):
            messagebox.showerror("Error", f"Keywords file '{self.keywords_file.get()}' not found.")
            return

        # Validate sleep time configuration
        sleep_min = self.sleep_min.get()
        sleep_max = self.sleep_max.get()
        if sleep_min <= 0 or sleep_max <= 0:
            messagebox.showerror("Error", "Sleep time must be greater than 0 seconds.")
            return
        if sleep_min > sleep_max:
            messagebox.showerror("Error", "Minimum sleep time cannot be greater than maximum sleep time.")
            return
        
        # Reset state
        self.is_running = True
        self.results_dict = {}
        self.reset_progress_counters()

        # Clear output file at start
        output_file = self.output_file.get()
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                pass  # Create empty file
            self.log_message(f"📄 Created empty output file: {output_file}")
        except Exception as e:
            self.log_message(f"❌ Error creating output file: {e}")

        # Update UI
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.status_label.config(text="Starting search...")
        
        # Start search in separate thread
        self.search_thread = threading.Thread(target=self.run_search, daemon=True)
        self.search_thread.start()
    
    def stop_search(self):
        self.is_running = False
        self.status_label.config(text="Stopping...")
        self.log_message("Stop requested by user")
    
    def worker_thread(self, thread_id, keyword_queue, proxy_rotator, num_results, output_file, sleep_min, sleep_max):
        """Worker thread function for parallel processing"""
        self.log_message(f"🚀 Worker thread {thread_id} started (sleep: {sleep_min}-{sleep_max}s)")

        while self.is_running:
            try:
                # Get keyword from queue (non-blocking with timeout)
                keyword = keyword_queue.get(timeout=1)
                if keyword is None:  # Sentinel value to stop thread
                    break

                self.log_message(f"🔍 Thread {thread_id} processing: {keyword}")

                # Update status (thread-safe)
                self.root.after(0, lambda k=keyword: self.status_label.config(text=f"Processing: {k[:50]}..."))

                # Search with retries
                urls = search_with_retries(keyword, num_results, proxy_rotator=proxy_rotator)

                # Store results in memory (thread-safe)
                with self.results_lock:
                    self.results_dict[keyword] = urls

                # Write result immediately to file (thread-safe)
                self.write_result_immediately(keyword, urls, output_file)

                # Update progress counters (thread-safe)
                with self.results_lock:
                    self.processed_count += 1
                    if urls:
                        self.successful_count += 1
                        self.log_message(f"✅ Thread {thread_id} found {len(urls)} URLs for: {keyword[:50]}...")
                    else:
                        self.failed_count += 1
                        self.log_message(f"❌ Thread {thread_id} no results for: {keyword[:50]}...")

                # Update GUI progress (thread-safe)
                self.root.after(0, lambda: self.update_progress(
                    self.processed_count, self.total_keywords,
                    self.successful_count, self.failed_count))

                # Mark task as done
                keyword_queue.task_done()

                # Independent delay for this thread with configurable range
                if self.is_running:
                    delay = random.uniform(sleep_min, sleep_max)
                    self.log_message(f"⏳ Thread {thread_id} waiting {delay:.1f}s...")
                    time.sleep(delay)

            except queue.Empty:
                # No more keywords in queue, continue checking
                continue
            except Exception as e:
                self.log_message(f"❌ Thread {thread_id} error: {e}")
                try:
                    keyword_queue.task_done()
                except:
                    pass

        self.log_message(f"🛑 Worker thread {thread_id} stopped")

    def run_search(self):
        """Main search function with true parallel processing"""
        try:
            # Read configuration
            keywords_file = self.keywords_file.get()
            proxy_file = self.proxy_file.get()
            output_file = self.output_file.get()
            num_threads = self.num_threads.get()
            num_results = self.num_results.get()
            test_mode = self.test_mode.get()
            sleep_min = self.sleep_min.get()
            sleep_max = self.sleep_max.get()

            # Validate sleep time configuration
            if sleep_min > sleep_max:
                sleep_min, sleep_max = sleep_max, sleep_min
                self.log_message(f"⚠️ Swapped sleep times: min={sleep_min}s, max={sleep_max}s")

            self.log_message(f"🚀 Starting PARALLEL search with {num_threads} worker threads")
            self.log_message(f"⏰ Sleep time per thread: {sleep_min}-{sleep_max} seconds")

            # Read keywords with filtering
            keywords = self.read_keywords_from_file(keywords_file)
            if not keywords:
                self.log_message("❌ No active keywords found after filtering!")
                return

            # Apply test mode
            if test_mode:
                keywords = keywords[:5]
                self.log_message(f"🧪 TEST MODE: Processing only first {len(keywords)} keywords")

            # Set total keywords for progress tracking
            self.total_keywords = len(keywords)
            self.log_message(f"📋 Found {len(keywords)} keywords to process in parallel")

            # Initialize proxy rotator
            proxy_rotator = None
            if os.path.exists(proxy_file):
                proxy_rotator = ProxyRotator(proxy_file)
                if proxy_rotator.proxies:
                    self.log_message(f"🔗 Loaded {len(proxy_rotator.proxies)} proxies")
                else:
                    self.log_message("⚠️ No proxies loaded - searching without proxies")
            else:
                self.log_message("⚠️ Proxy file not found - searching without proxies")

            # Create thread-safe keyword queue
            keyword_queue = queue.Queue()

            # Add all keywords to queue
            for keyword in keywords:
                keyword_queue.put(keyword)

            self.log_message(f"📤 Added {keyword_queue.qsize()} keywords to processing queue")

            # Start worker threads for parallel processing
            worker_threads = []
            for i in range(num_threads):
                thread = threading.Thread(
                    target=self.worker_thread,
                    args=(i+1, keyword_queue, proxy_rotator, num_results, output_file, sleep_min, sleep_max),
                    daemon=True
                )
                thread.start()
                worker_threads.append(thread)
                self.log_message(f"🔧 Started worker thread {i+1} (sleep: {sleep_min}-{sleep_max}s)")

            # Monitor progress while threads work in parallel
            while self.is_running and any(thread.is_alive() for thread in worker_threads):
                # Check if queue is empty and all tasks are done
                if keyword_queue.empty() and self.processed_count >= self.total_keywords:
                    break

                # Update status
                remaining = keyword_queue.qsize()
                if remaining > 0:
                    self.root.after(0, lambda r=remaining: self.status_label.config(
                        text=f"Processing... {r} keywords remaining"))

                time.sleep(2)  # Check every 2 seconds

            # Stop all worker threads gracefully
            self.log_message("🛑 Stopping worker threads...")
            for _ in range(num_threads):
                keyword_queue.put(None)  # Sentinel values to stop threads

            # Wait for all threads to complete
            for i, thread in enumerate(worker_threads):
                thread.join(timeout=5)
                if thread.is_alive():
                    self.log_message(f"⚠️ Thread {i+1} did not stop gracefully")
                else:
                    self.log_message(f"✅ Thread {i+1} stopped successfully")
            
            # Final statistics (results already saved real-time)
            with self.results_lock:
                total_urls = sum(len(urls) for urls in self.results_dict.values() if urls)
                final_processed = self.processed_count
                final_successful = self.successful_count
                final_failed = self.failed_count

            if self.is_running:  # Completed normally
                self.log_message(f"🎉 PARALLEL search completed!")
            else:  # Stopped by user
                self.log_message(f"⏹️ PARALLEL search stopped by user")

            self.log_message(f"📊 Final statistics:")
            self.log_message(f"   Total processed: {final_processed}/{self.total_keywords}")
            self.log_message(f"   Successful: {final_successful}")
            self.log_message(f"   Failed: {final_failed}")
            self.log_message(f"   Success rate: {(final_successful/final_processed*100) if final_processed > 0 else 0:.1f}%")
            self.log_message(f"   Total URLs found: {total_urls}")
            self.log_message(f"   Results saved to: {output_file}")

            # Update final progress
            self.root.after(0, lambda: self.update_progress(
                final_processed, self.total_keywords,
                final_successful, final_failed))

            # Update final status
            self.root.after(0, lambda: self.status_label.config(
                text=f"Completed: {final_successful}/{final_processed} successful"))
            
        except Exception as e:
            self.log_message(f"Error: {e}")
            messagebox.showerror("Error", f"Search failed: {e}")
        
        finally:
            # Reset UI
            self.is_running = False
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL))
            self.root.after(0, lambda: self.stop_button.config(state=tk.DISABLED))
            self.root.after(0, lambda: self.status_label.config(text="Ready"))

def main():
    root = tk.Tk()
    app = GoogleSearchGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
