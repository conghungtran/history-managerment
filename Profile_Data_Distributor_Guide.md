# Profile Data Distributor - Complete Guide

## 🎯 **Overview**

The Profile Data Distributor fetches browser profiles from an API and randomly distributes search results data to individual profile files. Each profile gets its own `.txt` file with a random subset of the search results.

## 📋 **Process Flow**

```
1. Fetch Profiles → API Call → Get N profiles
2. Read Search Results → File Read → Get M lines  
3. Random Distribution → Each profile gets K lines
4. Create Files → N profile files created
```

## 🔧 **Configuration Parameters**

### **K Value (lines_per_profile)**
- **Default**: 50 lines per profile
- **Adjustable**: Set any value from 1 to total available lines
- **Auto-adjustment**: If not enough lines available, reduces automatically

### **Duplicate Strategy (allow_duplicates)**
- **True**: Same line can appear in multiple profile files (with replacement)
- **False**: Each line used only once across all profiles (without replacement)

### **API Configuration**
- **URL**: `http://127.0.0.1:19995/api/v3/profiles`
- **Pagination**: Automatically handles multiple pages
- **Timeout**: 10 seconds per request

## 📊 **API Response Format**

```json
{
  "success": true,
  "data": [
    {
      "id": "a494c6ae-472b-4411-a722-39b18f39d5b1",
      "name": "P-20250825-0002",
      "raw_proxy": null,
      "profile_path": "Av0vZluyIp-25082025",
      "browser_type": "Chrome",
      "browser_version": "137.0.7151.41",
      "note": null,
      "group_id": 1,
      "created_at": "2025-08-25T06:59:50"
    }
  ],
  "pagination": {"total": 2, "page": 1, "page_size": 50, "total_page": 1},
  "message": "OK"
}
```

## 📁 **Input/Output Files**

### **Input File**: `search_results.txt`
```
Python programming|url1|url2|url3
*** Machine learning|url1|url2    # Filtered lines supported
Web scraping|url1|url2|url3
Data analysis|url1|url2
```

### **Output Files**: `{profile_name}.txt`
```
P-20250825-0001.txt
P-20250825-0002.txt
P-20250825-0003.txt
...
```

## 🚀 **Usage Methods**

### **Method 1: Easy Runner**
```bash
python run_distributor.py
```

### **Method 2: Direct Import**
```python
from profile_data_distributor import ProfileDataDistributor

distributor = ProfileDataDistributor(
    api_url="http://127.0.0.1:19995/api/v3/profiles",
    results_file="search_results.txt",
    lines_per_profile=50,
    allow_duplicates=True
)

success = distributor.run()
```

### **Method 3: Custom Configuration**
```python
# High distribution - many lines per profile
distributor = ProfileDataDistributor(
    lines_per_profile=100,
    allow_duplicates=True
)

# Unique distribution - no duplicates
distributor = ProfileDataDistributor(
    lines_per_profile=20,
    allow_duplicates=False
)
```

## 📊 **Distribution Examples**

### **Example 1: 5 Profiles, 100 Lines, K=20, Duplicates=True**
```
📊 Distribution:
   Total profiles: 5
   Total lines available: 100
   Lines per profile: 20
   Total distributed: 100 lines (5 × 20)
   Duplicates: Allowed

📁 Output:
   P-20250825-0001.txt (20 lines)
   P-20250825-0002.txt (20 lines)
   P-20250825-0003.txt (20 lines)
   P-20250825-0004.txt (20 lines)
   P-20250825-0005.txt (20 lines)
```

### **Example 2: 3 Profiles, 50 Lines, K=15, Duplicates=False**
```
📊 Distribution:
   Total profiles: 3
   Total lines available: 50
   Lines per profile: 15
   Total distributed: 45 lines (3 × 15)
   Remaining unused: 5 lines
   Duplicates: Not allowed

📁 Output:
   P-20250825-0001.txt (15 unique lines)
   P-20250825-0002.txt (15 unique lines)
   P-20250825-0003.txt (15 unique lines)
```

## ⚠️ **Error Handling**

### **API Errors**
- **Connection Error**: API server not running
- **Timeout Error**: Request takes too long
- **HTTP Error**: Invalid response codes
- **JSON Error**: Malformed response data

### **File Errors**
- **File Not Found**: search_results.txt missing
- **Permission Error**: Cannot write profile files
- **Encoding Error**: Invalid file encoding

### **Data Errors**
- **Insufficient Data**: Not enough lines for distribution
- **Empty Response**: No profiles returned from API
- **Invalid Format**: Malformed search results

## 🧪 **Testing**

### **Test with Mock Data**
```bash
python simple_test_distributor.py
```

### **Test Output**
```
🧪 TESTING DISTRIBUTION LOGIC
📊 Test Data: 3 profiles, 12 search results
📋 Scenario 1: Allow Duplicates (K=3) ✅
📋 Scenario 2: No Duplicates (K=2) ✅
✅ All tests passed!
```

## 💡 **Best Practices**

### **Configuration Recommendations**
- **Start Small**: Test with K=10-20 first
- **Monitor Resources**: Large K values create many files
- **Check Duplicates**: Use `allow_duplicates=False` for unique distribution

### **File Management**
- **Backup Original**: Keep search_results.txt safe
- **Clean Directory**: Remove old profile files before running
- **Check Permissions**: Ensure write access to directory

### **API Considerations**
- **Server Status**: Verify API server is running
- **Network**: Check connectivity to 127.0.0.1:19995
- **Pagination**: Script handles multiple pages automatically

## 🔍 **Troubleshooting**

### **Common Issues**

#### **"Connection Error: Cannot connect to API"**
```bash
# Check if API server is running
curl http://127.0.0.1:19995/api/v3/profiles

# Or check in browser
# http://127.0.0.1:19995/api/v3/profiles
```

#### **"File not found: search_results.txt"**
```bash
# Check if file exists
ls search_results.txt

# Create sample file if needed
echo "test keyword|http://example.com" > search_results.txt
```

#### **"Not enough lines for distribution"**
- Reduce `lines_per_profile` value
- Or set `allow_duplicates=True`

## 📈 **Performance Considerations**

### **Memory Usage**
- **Lines in Memory**: All search results loaded at once
- **Profile Data**: Minimal memory footprint
- **File I/O**: Sequential writing, efficient

### **Time Complexity**
- **API Calls**: O(pages) - depends on pagination
- **File Reading**: O(lines) - linear read
- **Distribution**: O(profiles × K) - depends on configuration

### **Scalability**
- **Profiles**: Handles hundreds of profiles efficiently
- **Lines**: Can process thousands of search results
- **Files**: Limited by filesystem and disk space

## 🎯 **Summary**

The Profile Data Distributor provides a flexible, robust solution for distributing search results data across multiple browser profiles. With comprehensive error handling, configurable parameters, and efficient algorithms, it's ready for production use.

**Key Features:**
- ✅ API integration with pagination support
- ✅ Flexible distribution strategies
- ✅ Comprehensive error handling
- ✅ Configurable parameters
- ✅ File format preservation
- ✅ Testing and validation tools
