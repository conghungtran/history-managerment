# Flexible File Naming System - Complete Guide

## 🎯 **Overview**

The Flexible File Naming System replaces the simple "Number of files (N)" input with a more powerful naming configuration that allows users to specify custom prefixes and number ranges for generated files.

## 🔧 **New Configuration Interface**

### **Replaced Component:**
```
❌ OLD: Number of files (N): [5] ▼
```

### **New Components:**
```
✅ NEW: File naming configuration
├── File prefix: [user]
├── Start number: [1] ▼
└── End number: [5] ▼
```

## 📝 **File Naming Pattern**

### **Format:** `{prefix}_{number}.txt`
- **{prefix}**: User-entered text (e.g., "user", "client", "batch")
- **{number}**: Sequential numbers from start to end (inclusive)

### **Examples:**
```
Prefix="user", Start=1, End=5
→ user_1.txt, user_2.txt, user_3.txt, user_4.txt, user_5.txt

Prefix="client", Start=10, End=12
→ client_10.txt, client_11.txt, client_12.txt

Prefix="batch", Start=100, End=101
→ batch_100.txt, batch_101.txt

Prefix="test", Start=42, End=42
→ test_42.txt (single file)
```

## ✅ **Validation Rules**

### **File Prefix Validation:**
- **Not empty**: Prefix cannot be blank
- **Valid characters**: Only letters, numbers, underscores, and hyphens
- **Regex pattern**: `^[a-zA-Z0-9_-]+$`

### **Number Range Validation:**
- **Start ≤ End**: Start number must be ≤ end number
- **Positive numbers**: Start number must be ≥ 1
- **File count**: Calculated as `(end - start + 1)`

### **Validation Examples:**
```
✅ Valid Configurations:
   user, 1-5     → 5 files
   client, 10-15 → 6 files
   batch, 100-103 → 4 files
   test, 42-42   → 1 file

❌ Invalid Configurations:
   "", 1-5           → Empty prefix
   "user@batch", 1-5 → Invalid characters
   "user", 10-5      → Start > End
   "user", 0-5       → Start < 1
   "user", -1-5      → Negative start
```

## 🎮 **GUI Interface**

### **Configuration Layout:**
```
File Distribution Configuration
├── File naming configuration
│   ├── File prefix: [user]
│   ├── Start number: [1] ▼ (range: 1-9999)
│   └── End number: [5] ▼ (range: 1-9999)
├── Results File: [search_results.txt] [Browse]
├── Output Directory: [.] [Browse]
└── Settings:
    ├── Lines per file (K): [10] ▼
    └── ☑ Allow duplicates
```

### **Dynamic Status Display:**
```
Files to generate: 5 (user_1.txt to user_5.txt)
Files to generate: 1 (test_42.txt)
Files to generate: Invalid range (start > end)
```

## 🔍 **Validation Process**

### **Real-time Validation:**
- **Automatic updates**: Status changes as user types/selects
- **Error detection**: Immediate feedback for invalid configurations
- **Visual feedback**: Clear error messages in status display

### **Pre-distribution Validation:**
```
🔍 Validating distribution settings...
❌ File prefix cannot be empty
❌ File prefix can only contain letters, numbers, underscores, and hyphens
❌ Start number (10) must be ≤ end number (5)
❌ Start number must be ≥ 1
✅ Settings validated successfully!
```

## 🚀 **Distribution Process**

### **File Creation Logic:**
```python
# Get naming parameters
prefix = self.file_prefix.get()
start_num = self.start_number.get()
end_num = self.end_number.get()

# Create files with custom naming
for file_num in range(start_num, end_num + 1):
    filename = f"{prefix}_{file_num}.txt"
    filepath = os.path.join(output_dir, filename)
    # ... create file with content
```

### **Distribution Log:**
```
🚀 Starting File Distribution
📁 Output directory: C:\Users\John\output
📝 File naming: client_10.txt to client_15.txt
📄 Reading search_results.txt...
📊 Found 164 lines in results file
🎯 Creating 6 files with 10 lines each
📝 Creating client_10.txt...
✅ Created client_10.txt with 10 lines
📝 Creating client_11.txt...
✅ Created client_11.txt with 10 lines
...
🎉 Distribution completed successfully!
📁 Created 6 files in: C:\Users\John\output
   client_10.txt
   client_11.txt
   client_12.txt
   client_13.txt
   client_14.txt
   client_15.txt
```

## 💡 **Use Cases**

### **1. Client-specific Batches**
```
Prefix: "client"
Start: 1, End: 10
Result: client_1.txt, client_2.txt, ..., client_10.txt
```

### **2. Sequential Processing**
```
Prefix: "batch"
Start: 100, End: 150
Result: batch_100.txt, batch_101.txt, ..., batch_150.txt
```

### **3. User Account Files**
```
Prefix: "user"
Start: 1001, End: 1050
Result: user_1001.txt, user_1002.txt, ..., user_1050.txt
```

### **4. Test Data Sets**
```
Prefix: "test"
Start: 1, End: 5
Result: test_1.txt, test_2.txt, test_3.txt, test_4.txt, test_5.txt
```

### **5. Single File Generation**
```
Prefix: "special"
Start: 42, End: 42
Result: special_42.txt
```

## 🧪 **Testing Results**

### **Validation Test Results:**
```
✅ Basic user files (user, 1-5): 5 files
✅ Client batch (client, 10-15): 6 files
✅ Custom range (batch, 100-103): 4 files
✅ Single file (test, 42-42): 1 file
✅ Large range (data, 1-100): 100 files
✅ Empty prefix validation: Correctly rejected
✅ Invalid characters validation: Correctly rejected
✅ Invalid range validation: Correctly rejected
✅ Zero/negative start validation: Correctly rejected
```

### **File Creation Test:**
```
✅ Created: demo_3.txt (135 bytes, 2 lines)
✅ Created: demo_4.txt (137 bytes, 2 lines)
✅ Created: demo_5.txt (124 bytes, 2 lines)
✅ Created: demo_6.txt (132 bytes, 2 lines)
✅ Created: demo_7.txt (135 bytes, 2 lines)
```

## ✅ **Benefits Over Fixed Naming**

### **Flexibility:**
- **Custom prefixes**: Meaningful file names for different purposes
- **Number ranges**: Start from any number, not just 1
- **Sequential control**: Precise control over file numbering
- **Single files**: Can create just one file if needed

### **Organization:**
- **Project-specific**: Different prefixes for different projects
- **Client separation**: client_1.txt vs user_1.txt vs batch_1.txt
- **Batch processing**: Sequential batches with different number ranges
- **Clear identification**: File purpose obvious from name

### **Professional Usage:**
- **Client deliverables**: Professional naming conventions
- **Data processing**: Sequential batch identification
- **Testing**: Organized test data sets
- **Scalability**: Handle large number ranges efficiently

## 🔧 **Technical Implementation**

### **GUI Components:**
```python
# File naming configuration
naming_frame = ttk.Frame(dist_config_frame)

# File prefix
self.file_prefix = tk.StringVar(value="user")
ttk.Entry(naming_frame, textvariable=self.file_prefix, width=15)

# Start number
self.start_number = tk.IntVar(value=1)
ttk.Spinbox(naming_frame, from_=1, to=9999, textvariable=self.start_number)

# End number
self.end_number = tk.IntVar(value=5)
ttk.Spinbox(naming_frame, from_=1, to=9999, textvariable=self.end_number)
```

### **Validation Methods:**
```python
def validate_file_naming(self):
    """Validate file naming parameters"""
    prefix = self.file_prefix.get().strip()
    
    # Validate prefix
    if not prefix:
        return False, "File prefix cannot be empty"
    
    if not re.match(r'^[a-zA-Z0-9_-]+$', prefix):
        return False, "File prefix can only contain letters, numbers, underscores, and hyphens"
    
    # Validate range
    start = self.start_number.get()
    end = self.end_number.get()
    
    if start > end:
        return False, f"Start number ({start}) must be ≤ end number ({end})"
    
    return True, "File naming is valid"
```

## 🎯 **Best Practices**

### **Naming Conventions:**
- **Descriptive prefixes**: Use meaningful names (client, user, batch, test)
- **Consistent format**: Stick to one naming scheme per project
- **Avoid special chars**: Only use letters, numbers, underscores, hyphens
- **Reasonable ranges**: Don't create unnecessarily large ranges

### **Range Planning:**
- **Start from 1**: For simple sequential files
- **Start from higher numbers**: For continuation of existing batches
- **Single files**: Use same start and end number
- **Batch sizes**: Consider processing capabilities

The Flexible File Naming System provides complete control over file naming while maintaining simplicity and validation! 📝✨
