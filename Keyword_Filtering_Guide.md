# Keyword Filtering - Hướng Dẫn Sử Dụng

## 🚫 Tính Năng Mới: Keyword Filtering với "***"

### 🎯 **Mục Đích:**
Cho phép tạm thời disable keywords mà không cần xóa khỏi file bằng cách thêm "***" vào dòng đó.

### 🔧 **Cách Hoạt Động:**
- Khi đọc file keywords, GUI sẽ skip mọi dòng chứa "***"
- Filtered keywords không được đếm vào tổng số keywords
- Không được xử lý bởi worker threads
- Log chi tiết số keywords bị filtered

## 📋 Filtering Rules

### ✅ **Được Xử Lý (Active):**
```
Python programming tutorial
Machine learning basics
Web scraping guide
Data analysis methods
```

### 🚫 **Bị Lọc (Filtered):**
```
*** Python programming tutorial    # Bắt đầu với ***
Machine learning basics ***        # Kết thúc với ***
Web *** scraping guide             # *** ở giữa
*** Data *** analysis ***          # Nhiều ***
***                                # Chỉ có ***
```

### 🔍 **Pattern Matching:**
- **Case-sensitive**: Chỉ "***" (3 dấu sao)
- **Position-independent**: Có thể ở bất kỳ đâu trong dòng
- **Exact match**: "**" hoặc "****" sẽ không bị filtered

## 📊 Log Messages

### **Khi Có Filtering:**
```
📋 Total lines read: 15
🚫 Filtered line 2: *** Machine learning basics
🚫 Filtered line 5: *** Artificial intelligence overview
🚫 Filtered line 7: JavaScript frameworks ***
🚫 Filtered line 9: Node.js *** backend development
🚫 Filtered out 4 keywords containing '***'
✅ Active keywords: 11
🚀 Starting PARALLEL search with 2 worker threads
📋 Found 11 keywords to process in parallel
```

### **Khi Không Có Filtering:**
```
📋 Read 15 keywords (no filtering needed)
🚀 Starting PARALLEL search with 2 worker threads
📋 Found 15 keywords to process in parallel
```

## 💡 Use Cases

### 🎯 **1. Temporary Disable**
```
# Tạm thời không chạy keywords này
Python programming
*** Machine learning  # Đang có vấn đề rate limit
Web scraping
*** Data analysis      # Chưa cần thiết
```

### 🎯 **2. A/B Testing**
```
# Group A - Test hiện tại
React tutorial
Vue.js guide

# Group B - Test sau
*** Angular framework
*** Svelte development
```

### 🎯 **3. Category Management**
```
# E-commerce keywords (active)
online shopping
product reviews

# Finance keywords (disabled)
*** credit card offers
*** loan applications
*** investment advice
```

### 🎯 **4. Seasonal Control**
```
# Summer keywords (active)
beach vacation
summer fashion

# Winter keywords (disabled)
*** ski resorts
*** winter clothing
*** Christmas gifts
```

### 🎯 **5. Debug Mode**
```
# Test với ít keywords
Python basics
*** JavaScript advanced
*** React framework
*** Node.js backend
*** Database design
```

## 🧪 Testing Guide

### **1. Tạo Test File:**
```bash
python test_keyword_filtering.py
# Tạo filtering_test_keywords.txt với 15 keywords (6 filtered, 9 active)
```

### **2. Chạy GUI Test:**
```
Keywords File: filtering_test_keywords.txt
Output File: filtering_test_results.txt
Threads: 2
Sleep: 5-10s
Test mode: TẮT
```

### **3. Expected Results:**
- **Log**: Hiển thị 6 keywords bị filtered
- **Progress**: 0/9 → 9/9 (chỉ đếm active keywords)
- **Output**: File chỉ có 9 dòng kết quả

### **4. Manual Testing:**
```
# Thêm *** vào keyword bất kỳ
Python programming
*** Machine learning  # Thêm *** này

# Chạy lại → Machine learning sẽ bị skip
# Xóa *** → Machine learning được process lại
```

## 📈 Performance Impact

### **Filtering Overhead:**
- **Minimal**: Chỉ string comparison "***" in line
- **Memory**: Không load filtered keywords vào memory
- **Processing**: Filtered keywords không được queue cho workers

### **Progress Tracking:**
- **Total count**: Chỉ tính active keywords
- **Progress bar**: 0/active_count → active_count/active_count
- **Statistics**: Chỉ dựa trên active keywords

## 🔧 Implementation Details

### **Filtering Logic:**
```python
def read_keywords_from_file(self, filename):
    filtered_keywords = []
    filtered_count = 0
    
    for line_num, line in enumerate(file, 1):
        original_line = line.strip()
        if not original_line:
            continue
            
        if "***" in original_line:
            filtered_count += 1
            self.log_message(f"🚫 Filtered line {line_num}: {original_line[:60]}...")
        else:
            filtered_keywords.append(original_line)
    
    return filtered_keywords
```

### **Integration Points:**
- **File Reading**: Filtering tại điểm đọc file
- **Queue Population**: Chỉ active keywords vào queue
- **Progress Tracking**: Total count = active keywords only
- **Logging**: Chi tiết filtering statistics

## 📝 Best Practices

### ✅ **Nên:**
- Sử dụng *** ở đầu dòng để dễ nhìn
- Thêm comment giải thích: `*** keyword # reason`
- Test với file nhỏ trước khi apply lên file lớn
- Backup file trước khi thêm nhiều ***

### ❌ **Không nên:**
- Sử dụng ** hoặc **** (chỉ *** mới work)
- Quên remove *** khi muốn enable lại
- Dựa vào filtering để permanent delete (nên xóa hẳn)

## 🎯 Practical Examples

### **Example 1: Problematic Keywords**
```
# File: keyword.txt
best credit cards 2024
personal loans online
*** payday loans fast    # Hay bị rate limit
investment strategies
*** crypto trading       # Từ khóa nhạy cảm
retirement planning
```

### **Example 2: Development Phases**
```
# Phase 1: Basic keywords
Python tutorial
JavaScript guide

# Phase 2: Advanced (disabled for now)
*** React advanced patterns
*** Node.js microservices
*** Docker containerization

# Phase 3: Expert (future)
*** Kubernetes orchestration
*** AWS architecture
```

### **Example 3: Market Research**
```
# Current market focus
smartphone reviews
laptop comparisons

# Future research (disabled)
*** tablet market analysis
*** smartwatch trends
*** VR headset reviews
```

## 🚀 Benefits

### ✅ **Flexibility:**
- Không cần tạo file riêng cho subset keywords
- Easy enable/disable bằng cách thêm/xóa ***
- Maintain context trong cùng 1 file

### ✅ **Development:**
- Quick debugging với subset keywords
- A/B testing dễ dàng
- Phased rollout keywords

### ✅ **Management:**
- Temporary disable problematic keywords
- Seasonal keyword control
- Category-based filtering

### ✅ **Safety:**
- Không mất keywords (chỉ disable)
- Easy rollback (xóa ***)
- Clear visual indicator

Keyword filtering giúp quản lý keywords linh hoạt và hiệu quả hơn! 🎯
