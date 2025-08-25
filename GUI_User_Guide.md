# Enhanced Google Search GUI - User Guide

## Overview

The GUI application (`google_search_gui.py`) provides a user-friendly interface for the enhanced Google search tool with real-time progress tracking and configurable settings.

## 🚀 Quick Start

### Method 1: Double-click launcher
```
Double-click: launch_gui.bat
```

### Method 2: Command line
```bash
.\venv\Scripts\Activate.ps1
python google_search_gui.py
```

## 🖥️ GUI Features

### Configuration Section
- **Keywords File**: Select your input keywords file (default: `keyword.txt`)
- **Proxy File**: Select your proxy list file (default: `proxy.txt`)  
- **Output File**: Choose where to save results (default: `search_results.txt`)
- **Threads**: Configure number of concurrent threads (1-10, default: 2)
- **Results per keyword**: Set how many URLs to find per keyword (1-20, default: 5)
- **Test Mode**: Check to process only first 5 keywords for testing

### Progress Section
- **Progress Bar**: Visual progress indicator (0-100%)
- **Status**: Current operation status
- **Progress Counter**: "X/Y keywords processed"
- **Success Counter**: "X successful, Y URLs found"

### Control Buttons
- **Start Search**: Begin the search process
- **Stop Search**: Gracefully stop the current search
- **Clear Log**: Clear the log display
- **Open Results**: Open the results file in default text editor

### Log Section
- **Real-time Log**: Shows all operations, errors, and progress
- **Scrollable**: Automatically scrolls to show latest entries
- **Timestamped**: Each entry shows time for easy tracking

## ⚙️ Configuration Options

### Thread Settings
- **1 Thread**: Slowest but most conservative (recommended for unstable proxies)
- **2 Threads**: Balanced speed and stability (default, recommended)
- **3-5 Threads**: Faster but may trigger rate limits more easily
- **6+ Threads**: Fast but higher risk of being blocked

### Results per Keyword
- **1-3 Results**: Fast searches, minimal data
- **5 Results**: Good balance (default)
- **10+ Results**: More comprehensive but slower

### Test Mode
- **Enabled**: Process only first 5 keywords (recommended for initial testing)
- **Disabled**: Process all keywords in the file

## 📊 Progress Monitoring

### Real-time Updates
- Progress bar updates as each keyword is processed
- Status shows current keyword being searched
- Success counter tracks successful vs failed searches
- Log shows detailed information about each operation

### Status Messages
- **"Ready"**: Application is idle, ready to start
- **"Starting search..."**: Initializing search process
- **"Processing: [keyword]"**: Currently searching for specific keyword
- **"Stopping..."**: Gracefully shutting down search

## 🔧 Usage Tips

### Before Starting
1. Ensure `keyword.txt` exists with your keywords (one per line)
2. Ensure `proxy.txt` exists with your proxies (IP:PORT:USERNAME:PASSWORD format)
3. Choose appropriate thread count (start with 2)
4. Enable test mode for first run to verify everything works

### During Search
- Monitor the log for any errors or issues
- Watch success rate - if very low, consider reducing threads
- Use Stop button for graceful shutdown (don't close window abruptly)

### After Search
- Click "Open Results" to view the output file
- Check log for final statistics
- Results are saved in format: `keyword|url1|url2|url3|...`

## 🚨 Troubleshooting

### Common Issues

**GUI doesn't start**
- Ensure virtual environment is activated
- Check that tkinter is available: `python -c "import tkinter"`

**No keywords loaded**
- Verify keywords file path is correct
- Ensure file exists and contains keywords (one per line)

**No proxies loaded**
- Check proxy file path
- Verify proxy format: `IP:PORT:USERNAME:PASSWORD`
- Application will work without proxies but may hit rate limits

**Low success rate**
- Reduce number of threads
- Check proxy quality
- Enable test mode to debug with fewer keywords

**Search stops unexpectedly**
- Check log for error messages
- Verify internet connection
- Try reducing thread count

### Error Messages

**"Keywords file not found"**
- Browse and select correct keywords file
- Ensure file exists and is readable

**"No keywords found"**
- Check that keywords file contains data
- Ensure one keyword per line format

**"Proxy error"**
- Proxy may be invalid or blocked
- Application will try next proxy automatically

## 📁 File Structure

```
demo/
├── google_search_gui.py     # GUI application
├── google_search.py         # Core search engine
├── launch_gui.bat          # Windows launcher
├── keyword.txt             # Input keywords
├── proxy.txt              # Proxy list
├── search_results.txt     # Output results
└── search_log.txt         # Detailed logs
```

## 🎯 Best Practices

### For Stable Operation
1. Start with test mode enabled
2. Use 2 threads initially
3. Monitor success rate in real-time
4. Keep proxy list updated and valid

### For Maximum Speed
1. Use 3-5 threads (monitor for rate limiting)
2. Ensure high-quality proxy list
3. Process keywords in batches if needed

### For Troubleshooting
1. Enable test mode
2. Use single thread
3. Monitor log messages carefully
4. Test with simple keywords first

## 🔄 Workflow Example

1. **Setup**: Ensure keyword.txt and proxy.txt are ready
2. **Configure**: Set threads=2, results=5, enable test mode
3. **Test**: Click "Start Search" and monitor first 5 keywords
4. **Verify**: Check results file and success rate
5. **Scale**: Disable test mode and run full search
6. **Monitor**: Watch progress and adjust settings if needed

The GUI provides a much more user-friendly way to run your enhanced Google search with real-time feedback and easy configuration management!
