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
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(0, weight=1)

        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Create tabs
        self.create_search_tab()
        self.create_distributor_tab()

    def create_search_tab(self):
        # Google Search tab
        search_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(search_frame, text="Google Search")
        search_frame.columnconfigure(1, weight=1)
        
        # Configuration Section
        config_frame = ttk.LabelFrame(search_frame, text="Configuration", padding="10")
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
        progress_frame = ttk.LabelFrame(search_frame, text="Progress", padding="10")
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
        button_frame = ttk.Frame(search_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=(0, 10))
        
        self.start_button = ttk.Button(button_frame, text="Start Search", command=self.start_search)
        self.start_button.grid(row=0, column=0, padx=(0, 10))
        
        self.stop_button = ttk.Button(button_frame, text="Stop Search", command=self.stop_search, state=tk.DISABLED)
        self.stop_button.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Button(button_frame, text="Clear Log", command=self.clear_log).grid(row=0, column=2, padx=(0, 10))
        ttk.Button(button_frame, text="Open Results", command=self.open_results).grid(row=0, column=3)
        
        # Log Section
        log_frame = ttk.LabelFrame(search_frame, text="Log", padding="10")
        log_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 0))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        search_frame.rowconfigure(3, weight=1)
        
        # Log text area
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

    def create_distributor_tab(self):
        # File Distribution tab
        dist_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(dist_frame, text="File Distributor")
        dist_frame.columnconfigure(1, weight=1)

        # Configuration Section
        dist_config_frame = ttk.LabelFrame(dist_frame, text="File Distribution Configuration", padding="10")
        dist_config_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        dist_config_frame.columnconfigure(1, weight=1)

        # File naming configuration
        naming_frame = ttk.Frame(dist_config_frame)
        naming_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=2)

        # File prefix
        ttk.Label(naming_frame, text="File prefix:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.file_prefix = tk.StringVar(value="user")
        ttk.Entry(naming_frame, textvariable=self.file_prefix, width=15).grid(row=0, column=1, sticky=tk.W, padx=(0, 20))

        # Start number
        ttk.Label(naming_frame, text="Start number:").grid(row=0, column=2, sticky=tk.W, padx=(0, 10))
        self.start_number = tk.IntVar(value=1)
        ttk.Spinbox(naming_frame, from_=1, to=9999, width=8, textvariable=self.start_number).grid(row=0, column=3, sticky=tk.W, padx=(0, 20))

        # End number
        ttk.Label(naming_frame, text="End number:").grid(row=0, column=4, sticky=tk.W, padx=(0, 10))
        self.end_number = tk.IntVar(value=5)
        ttk.Spinbox(naming_frame, from_=1, to=9999, width=8, textvariable=self.end_number).grid(row=0, column=5, sticky=tk.W)

        # Results file
        ttk.Label(dist_config_frame, text="Results File:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.dist_results_file = tk.StringVar(value="search_results.txt")
        ttk.Entry(dist_config_frame, textvariable=self.dist_results_file, width=50).grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 5), pady=2)
        ttk.Button(dist_config_frame, text="Browse", command=self.browse_dist_results_file).grid(row=1, column=2, padx=(5, 0), pady=2)

        # Output directory
        ttk.Label(dist_config_frame, text="Output Directory:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.output_directory = tk.StringVar(value=".")
        ttk.Entry(dist_config_frame, textvariable=self.output_directory, width=50).grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(5, 5), pady=2)
        ttk.Button(dist_config_frame, text="Browse", command=self.browse_output_directory).grid(row=2, column=2, padx=(5, 0), pady=2)

        # Distribution settings
        dist_settings_frame = ttk.Frame(dist_config_frame)
        dist_settings_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))

        ttk.Label(dist_settings_frame, text="Lines per file (K):").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.lines_per_profile = tk.IntVar(value=10)
        lines_spinbox = ttk.Spinbox(dist_settings_frame, from_=1, to=1000, width=10, textvariable=self.lines_per_profile)
        lines_spinbox.grid(row=0, column=1, sticky=tk.W, padx=(0, 20))

        # Allow duplicates checkbox
        self.allow_duplicates = tk.BooleanVar(value=True)
        ttk.Checkbutton(dist_settings_frame, text="Allow duplicates (same line in multiple files)",
                       variable=self.allow_duplicates).grid(row=0, column=2, sticky=tk.W, padx=(0, 20))

        # File generation info section
        file_info_frame = ttk.LabelFrame(dist_frame, text="File Generation Information", padding="10")
        file_info_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        file_info_frame.columnconfigure(0, weight=1)

        # File status labels
        self.file_count_label = ttk.Label(file_info_frame, text="Files to generate: 5")
        self.file_count_label.grid(row=0, column=0, sticky=tk.W)

        self.lines_status_label = ttk.Label(file_info_frame, text="Results lines: Not loaded")
        self.lines_status_label.grid(row=1, column=0, sticky=tk.W)

        self.distribution_status_label = ttk.Label(file_info_frame, text="Distribution: Ready")
        self.distribution_status_label.grid(row=2, column=0, sticky=tk.W)

        # Control buttons for distributor
        dist_button_frame = ttk.Frame(dist_frame)
        dist_button_frame.grid(row=2, column=0, columnspan=2, pady=(0, 10))

        self.validate_button = ttk.Button(dist_button_frame, text="Validate Settings", command=self.validate_distribution_settings)
        self.validate_button.grid(row=0, column=0, padx=(0, 10))

        self.distribute_button = ttk.Button(dist_button_frame, text="Distribute Data", command=self.start_file_distribution, state=tk.DISABLED)
        self.distribute_button.grid(row=0, column=1, padx=(0, 10))

        # Add callbacks to update file count when naming changes
        self.file_prefix.trace('w', self.update_file_count_display)
        self.start_number.trace('w', self.update_file_count_display)
        self.end_number.trace('w', self.update_file_count_display)

        # Distribution log
        dist_log_frame = ttk.LabelFrame(dist_frame, text="Distribution Log", padding="10")
        dist_log_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        dist_log_frame.columnconfigure(0, weight=1)
        dist_log_frame.rowconfigure(0, weight=1)
        dist_frame.rowconfigure(3, weight=1)

        self.dist_log_text = scrolledtext.ScrolledText(dist_log_frame, height=15, state=tk.DISABLED)
        self.dist_log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Clear distribution log button
        ttk.Button(dist_log_frame, text="Clear Log", command=self.clear_dist_log).grid(row=1, column=0, pady=(5, 0))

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

    # Profile Distributor Methods
    def browse_dist_results_file(self):
        """Browse for results file for distribution"""
        filename = filedialog.askopenfilename(
            title="Select Results File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.dist_results_file.set(filename)

    def browse_output_directory(self):
        """Browse for output directory for user files"""
        directory = filedialog.askdirectory(
            title="Select Output Directory",
            initialdir=self.output_directory.get()
        )
        if directory:
            self.output_directory.set(directory)

    def dist_log_message(self, message):
        """Add message to distribution log"""
        def update_log():
            self.dist_log_text.config(state=tk.NORMAL)
            self.dist_log_text.insert(tk.END, f"{message}\n")
            self.dist_log_text.see(tk.END)
            self.dist_log_text.config(state=tk.DISABLED)

        if threading.current_thread() == threading.main_thread():
            update_log()
        else:
            self.root.after(0, update_log)

    def clear_dist_log(self):
        """Clear distribution log"""
        self.dist_log_text.config(state=tk.NORMAL)
        self.dist_log_text.delete(1.0, tk.END)
        self.dist_log_text.config(state=tk.DISABLED)

    def update_file_count_display(self, *args):
        """Update file count display when naming parameters change"""
        try:
            prefix = self.file_prefix.get()
            start = self.start_number.get()
            end = self.end_number.get()

            if start <= end:
                num_files = end - start + 1
                if num_files == 1:
                    file_range = f"{prefix}_{start}.txt"
                else:
                    file_range = f"{prefix}_{start}.txt to {prefix}_{end}.txt"
                self.file_count_label.config(text=f"Files to generate: {num_files} ({file_range})")
            else:
                self.file_count_label.config(text="Files to generate: Invalid range (start > end)")
        except tk.TclError:
            # Handle case when values are being updated
            self.file_count_label.config(text="Files to generate: Updating...")

    def get_file_count(self):
        """Calculate number of files based on start and end numbers"""
        try:
            start = self.start_number.get()
            end = self.end_number.get()
            return max(0, end - start + 1) if start <= end else 0
        except tk.TclError:
            return 0

    def validate_file_naming(self):
        """Validate file naming parameters"""
        prefix = self.file_prefix.get().strip()

        # Check prefix is not empty
        if not prefix:
            return False, "File prefix cannot be empty"

        # Check prefix contains only valid filename characters
        import re
        if not re.match(r'^[a-zA-Z0-9_-]+$', prefix):
            return False, "File prefix can only contain letters, numbers, underscores, and hyphens"

        # Check number range
        try:
            start = self.start_number.get()
            end = self.end_number.get()

            if start > end:
                return False, f"Start number ({start}) must be ≤ end number ({end})"

            if start < 1:
                return False, "Start number must be ≥ 1"

            return True, "File naming is valid"

        except tk.TclError:
            return False, "Invalid number values"

    def validate_distribution_settings(self):
        """Validate settings and prepare for distribution"""
        def validate_settings():
            try:
                self.dist_log_message("🔍 Validating distribution settings...")

                # Check results file
                results_file = self.dist_results_file.get()
                if not os.path.exists(results_file):
                    self.dist_log_message(f"❌ Results file not found: {results_file}")
                    return

                # Check output directory
                output_dir = self.output_directory.get()
                if not os.path.exists(output_dir):
                    self.dist_log_message(f"❌ Output directory not found: {output_dir}")
                    return

                if not os.path.isdir(output_dir):
                    self.dist_log_message(f"❌ Output path is not a directory: {output_dir}")
                    return

                # Validate file naming
                naming_valid, naming_message = self.validate_file_naming()
                if not naming_valid:
                    self.dist_log_message(f"❌ {naming_message}")
                    return

                # Read and count lines
                with open(results_file, 'r', encoding='utf-8') as f:
                    lines = [line.strip() for line in f if line.strip()]

                # Get file parameters
                num_files = self.get_file_count()
                lines_per_file = self.lines_per_profile.get()
                allow_duplicates = self.allow_duplicates.get()
                prefix = self.file_prefix.get()
                start_num = self.start_number.get()
                end_num = self.end_number.get()

                # Update status
                self.lines_status_label.config(text=f"Results lines: {len(lines)} loaded")

                # Validate distribution feasibility
                if not allow_duplicates:
                    total_needed = num_files * lines_per_file
                    if total_needed > len(lines):
                        self.dist_log_message(f"⚠️  Warning: Need {total_needed} lines but only have {len(lines)}")
                        self.dist_log_message(f"   Either enable duplicates or reduce files/lines per file")
                        max_per_file = len(lines) // num_files if num_files > 0 else 0
                        self.dist_log_message(f"   Max lines per file without duplicates: {max_per_file}")
                        return

                # Show distribution plan
                self.dist_log_message(f"✅ Settings validated successfully!")
                self.dist_log_message(f"📊 Distribution plan:")
                self.dist_log_message(f"   Files to create: {num_files} ({prefix}_{start_num}.txt to {prefix}_{end_num}.txt)")
                self.dist_log_message(f"   Lines per file: {lines_per_file}")
                self.dist_log_message(f"   Total lines available: {len(lines)}")
                self.dist_log_message(f"   Output directory: {output_dir}")
                self.dist_log_message(f"   Allow duplicates: {allow_duplicates}")

                self.distribution_status_label.config(text=f"Distribution: Ready ({num_files} files × {lines_per_file} lines)")

                # Enable distribute button
                self.root.after(0, lambda: self.distribute_button.config(state=tk.NORMAL))

            except Exception as e:
                self.dist_log_message(f"❌ Error validating settings: {e}")

        # Run in background thread
        threading.Thread(target=validate_settings, daemon=True).start()

    def start_file_distribution(self):
        """Start the file distribution process"""
        def run_distribution():
            try:
                self.dist_log_message("🚀 Starting File Distribution")
                self.dist_log_message("=" * 50)

                # Disable button during distribution
                self.root.after(0, lambda: self.distribute_button.config(state=tk.DISABLED))
                self.root.after(0, lambda: self.distribution_status_label.config(text="Distribution: Running..."))

                # Get settings
                results_file = self.dist_results_file.get()
                output_dir = self.output_directory.get()
                prefix = self.file_prefix.get()
                start_num = self.start_number.get()
                end_num = self.end_number.get()
                num_files = self.get_file_count()
                lines_per_file = self.lines_per_profile.get()
                allow_duplicates = self.allow_duplicates.get()

                # Validate settings
                if not os.path.exists(output_dir):
                    self.dist_log_message(f"❌ Output directory not found: {output_dir}")
                    return

                naming_valid, naming_message = self.validate_file_naming()
                if not naming_valid:
                    self.dist_log_message(f"❌ {naming_message}")
                    return

                self.dist_log_message(f"📁 Output directory: {output_dir}")
                self.dist_log_message(f"📝 File naming: {prefix}_{start_num}.txt to {prefix}_{end_num}.txt")

                # Read results file
                self.dist_log_message(f"📄 Reading {results_file}...")
                with open(results_file, 'r', encoding='utf-8') as f:
                    all_lines = [line.strip() for line in f if line.strip()]

                self.dist_log_message(f"📊 Found {len(all_lines)} lines in results file")
                self.dist_log_message(f"🎯 Creating {num_files} files with {lines_per_file} lines each")
                self.dist_log_message(f"🔄 Duplicates allowed: {allow_duplicates}")

                # Validate data availability
                if not allow_duplicates:
                    total_needed = num_files * lines_per_file
                    if total_needed > len(all_lines):
                        self.dist_log_message(f"⚠️  Warning: Need {total_needed} lines but only have {len(all_lines)}")
                        self.dist_log_message(f"   Reducing lines per file to {len(all_lines) // num_files}")
                        lines_per_file = max(1, len(all_lines) // num_files)

                used_lines = set() if not allow_duplicates else None
                created_files = []

                # Create files with custom naming
                for file_num in range(start_num, end_num + 1):
                    filename = f"{prefix}_{file_num}.txt"
                    filepath = os.path.join(output_dir, filename)
                    self.dist_log_message(f"📝 Creating {filename}...")

                    # Select random lines for this file
                    if allow_duplicates:
                        # With replacement - can reuse lines
                        selected_lines = random.sample(all_lines, min(lines_per_file, len(all_lines)))
                    else:
                        # Without replacement - each line used only once
                        available_lines = [line for line in all_lines if line not in used_lines]

                        if len(available_lines) < lines_per_file:
                            self.dist_log_message(f"⚠️  Only {len(available_lines)} lines available for {filename}")
                            selected_lines = available_lines
                        else:
                            selected_lines = random.sample(available_lines, lines_per_file)

                        # Mark lines as used
                        used_lines.update(selected_lines)

                    # Write file
                    with open(filepath, 'w', encoding='utf-8') as f:
                        for line in selected_lines:
                            f.write(line + '\n')

                    created_files.append(filepath)
                    self.dist_log_message(f"✅ Created {filename} with {len(selected_lines)} lines")

                # Success summary
                self.dist_log_message(f"\n🎉 Distribution completed successfully!")
                self.dist_log_message(f"📁 Created {len(created_files)} files in: {output_dir}")
                for filepath in created_files[:10]:  # Show first 10
                    filename = os.path.basename(filepath)
                    self.dist_log_message(f"   {filename}")
                if len(created_files) > 10:
                    self.dist_log_message(f"   ... and {len(created_files) - 10} more files")

                self.root.after(0, lambda: self.distribution_status_label.config(text="Distribution: Completed successfully"))

            except Exception as e:
                self.dist_log_message(f"\n❌ Distribution error: {e}")
                self.root.after(0, lambda: self.distribution_status_label.config(text="Distribution: Error"))

            finally:
                # Re-enable button
                self.root.after(0, lambda: self.distribute_button.config(state=tk.NORMAL))

        # Run in background thread
        threading.Thread(target=run_distribution, daemon=True).start()



def main():
    root = tk.Tk()
    app = GoogleSearchGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
