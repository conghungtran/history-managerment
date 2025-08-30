# File Distributor - Complete Guide

## 🎯 **Overview**

The File Distributor is a simplified, file-based distribution system that creates N user files (user_1.txt through user_N.txt), each containing K randomly selected lines from search_results.txt, without requiring any external API connection.

## 🔧 **Key Features**

### **Simplified Configuration:**
- **Number of files (N)**: 1-100 files to generate
- **Lines per file (K)**: 1-1000 lines per file
- **Allow duplicates**: Control whether same line can appear in multiple files
- **No API required**: Pure file-based operation

### **File Naming Convention:**
```
user_1.txt
user_2.txt
user_3.txt
...
user_N.txt
```

## 📊 **Distribution Logic**

### **With Duplicates (Sampling with Replacement):**
- Same line can appear in multiple user files
- Each file gets K randomly selected lines
- Total lines distributed: N × K
- Suitable when you have fewer lines than needed

### **Without Duplicates (Sampling without Replacement):**
- Each line can only appear in one user file
- Ensures unique distribution across files
- Maximum total lines: Available lines in search_results.txt
- Auto-adjusts K if insufficient lines available

## 🎮 **GUI Interface**

### **Configuration Section:**
```
File Distribution Configuration
├── Number of files (N): [5] ▼
├── Results File: [search_results.txt] [Browse]
└── Settings:
    ├── Lines per file (K): [10] ▼
    └── ☑ Allow duplicates (same line in multiple files)
```

### **File Generation Information:**
```
Files to generate: 5 (user_1.txt to user_5.txt)
Results lines: 25 loaded
Distribution: Ready (5 files × 10 lines)
```

### **Control Buttons:**
- **Validate Settings**: Check feasibility and load data
- **Distribute Data**: Create the user files

## 📋 **Usage Workflow**

### **Step 1: Configure Settings**
1. Set **Number of files (N)**: How many user files to create
2. Set **Lines per file (K)**: How many lines each file gets
3. Choose **Allow duplicates**: Distribution strategy
4. Verify **Results File**: Path to search_results.txt

### **Step 2: Validate**
1. Click **"Validate Settings"**
2. System checks file existence and feasibility
3. Shows distribution plan in log
4. Enables "Distribute Data" button if valid

### **Step 3: Distribute**
1. Click **"Distribute Data"**
2. System creates N user files with K lines each
3. Progress shown in Distribution Log
4. Files created in current directory

## 🧪 **Testing Examples**

### **Example 1: Small Test**
```
Settings: N=3, K=2, Duplicates=True
Input: 25 lines in search_results.txt
Output: user_1.txt, user_2.txt, user_3.txt (2 lines each)
Total distributed: 6 lines
```

### **Example 2: Medium Distribution**
```
Settings: N=5, K=4, Duplicates=False
Input: 25 lines in search_results.txt
Output: user_1.txt to user_5.txt (4 unique lines each)
Total distributed: 20 unique lines
```

### **Example 3: Large Distribution**
```
Settings: N=10, K=3, Duplicates=True
Input: 25 lines in search_results.txt
Output: user_1.txt to user_10.txt (3 lines each)
Total distributed: 30 lines (with duplicates)
```

## ⚠️ **Validation & Error Handling**

### **Feasibility Checks:**
- **File existence**: Validates search_results.txt exists
- **Insufficient data**: Warns if not enough lines for no-duplicate mode
- **Auto-adjustment**: Reduces K if necessary for unique distribution

### **Error Messages:**
```
❌ Results file not found: search_results.txt
⚠️  Warning: Need 50 lines but only have 25
   Either enable duplicates or reduce files/lines per file
   Max lines per file without duplicates: 5
```

## 📊 **Distribution Statistics**

### **With Duplicates Example:**
```
📊 Distribution Summary:
   Total lines distributed: 20
   Unique lines: 14
   Duplicate occurrences: 6
```

### **Without Duplicates Example:**
```
📊 Distribution Summary:
   Total lines distributed: 20
   Unique lines: 20
   Duplicate occurrences: 0
```

## 🔍 **Log Messages**

### **Validation Phase:**
```
🔍 Validating distribution settings...
📄 Reading search_results.txt...
📊 Found 25 lines in results file
✅ Settings validated successfully!
📊 Distribution plan:
   Files to create: 5
   Lines per file: 4
   Total lines available: 25
   Allow duplicates: True
```

### **Distribution Phase:**
```
🚀 Starting File Distribution
📄 Reading search_results.txt...
📊 Found 25 lines in results file
🎯 Creating 5 files with 4 lines each
🔄 Duplicates allowed: True
📝 Creating user_1.txt...
✅ Created user_1.txt with 4 lines
📝 Creating user_2.txt...
✅ Created user_2.txt with 4 lines
...
🎉 Distribution completed successfully!
```

## 💡 **Best Practices**

### **Recommended Settings:**
- **Testing**: N=5, K=3-5, Duplicates=True
- **Production**: N=10-20, K=10-50, Duplicates=False
- **Large scale**: N=50+, K=20+, Duplicates=True

### **File Management:**
- **Backup**: Keep original search_results.txt safe
- **Clean directory**: Remove old user_*.txt files before running
- **Verify output**: Check created files have expected content

### **Performance Considerations:**
- **Memory**: All lines loaded into memory during distribution
- **Disk space**: N × K lines will be written to disk
- **Time**: Linear with N × K, very fast for typical use cases

## 🚀 **Advantages Over API Version**

### **Simplicity:**
- ✅ No external API dependency
- ✅ No network connectivity required
- ✅ No API authentication or rate limiting
- ✅ Immediate operation

### **Reliability:**
- ✅ No connection timeouts
- ✅ No API server downtime
- ✅ Consistent performance
- ✅ Offline operation

### **Flexibility:**
- ✅ User-controlled file count
- ✅ Adjustable distribution parameters
- ✅ Simple file naming convention
- ✅ Easy to understand and debug

## 📁 **File Structure**

### **Input:**
```
search_results.txt (source data)
```

### **Output:**
```
user_1.txt    (K lines)
user_2.txt    (K lines)
user_3.txt    (K lines)
...
user_N.txt    (K lines)
```

### **Content Format:**
Each user file contains lines in the same format as search_results.txt:
```
keyword|url1|url2|url3|...
```

The File Distributor provides a simple, reliable, and efficient way to distribute search results data across multiple user files without external dependencies! 🎯
