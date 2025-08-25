# Sleep Time Configuration - Hướng Dẫn Sử Dụng

## ⏰ Tính Năng Mới: Configurable Sleep Time

### 🔧 **Giao Diện Mới:**
```
Settings:
Threads: [2] Results per keyword: [5] Sleep time (seconds): Min: [8] Max: [15]
☐ Test Mode (first 5 keywords only)
```

### 📊 **Các Tham Số:**
- **Min Sleep**: Thời gian sleep tối thiểu (1-60 giây)
- **Max Sleep**: Thời gian sleep tối đa (1-60 giây)  
- **Random Range**: Mỗi thread sẽ sleep ngẫu nhiên trong khoảng [min, max]

## 🎯 Khuyến Nghị Cấu Hình

### 📋 **Theo Tình Huống:**

| Tình Huống | Min-Max Sleep | Mô Tả | Success Rate |
|------------|---------------|-------|--------------|
| **Lần đầu test** | 15-25s | An toàn, ít bị block | ~90% |
| **Proxy chất lượng cao** | 8-15s | Cân bằng tốc độ/an toàn | ~80% |
| **Proxy nhiều, đa dạng** | 5-12s | Nhanh hơn với proxy tốt | ~70% |
| **Không có proxy** | 20-30s | Bắt buộc phải chậm | ~60% |
| **Keywords nhạy cảm** | 25-40s | Rất thận trọng | ~95% |
| **Test nhanh** | 3-8s | Chỉ để test, có thể bị block | ~50% |

### 🚀 **Theo Hiệu Suất:**

| Config | Sleep Range | Avg Time/Keyword | Est. Speed | Risk Level |
|--------|-------------|------------------|------------|------------|
| **Conservative** | 15-25s | ~25s | Chậm | Thấp |
| **Balanced** | 8-15s | ~16s | Trung bình | Trung bình |
| **Aggressive** | 3-8s | ~10s | Nhanh | Cao |
| **Very Fast** | 1-3s | ~7s | Rất nhanh | Rất cao |

## ⚡ Tác Động Hiệu Suất

### 📊 **Ví Dụ: 100 Keywords, 3 Threads**

```
Conservative (15-25s):
- Avg sleep: 20s
- Time per keyword: ~25s (5s search + 20s sleep)
- Total time: (100÷3) × 25s = ~833s (14 phút)

Balanced (8-15s):
- Avg sleep: 11.5s  
- Time per keyword: ~16.5s (5s search + 11.5s sleep)
- Total time: (100÷3) × 16.5s = ~550s (9 phút)

Aggressive (3-8s):
- Avg sleep: 5.5s
- Time per keyword: ~10.5s (5s search + 5.5s sleep)  
- Total time: (100÷3) × 10.5s = ~350s (6 phút)
```

## 🔄 Parallel Sleep Behavior

### 📝 **Timeline Demo (3 threads, sleep 5-10s):**
```
00:00 - Thread1: Start keyword1, Thread2: Start keyword2, Thread3: Start keyword3
00:03 - Thread1: Finish keyword1, sleep 7s, Thread2: Still working, Thread3: Still working
00:05 - Thread1: Sleeping, Thread2: Finish keyword2, sleep 9s, Thread3: Still working
00:07 - Thread1: Sleeping, Thread2: Sleeping, Thread3: Finish keyword3, sleep 5s
00:10 - Thread1: Wake up → keyword4, Thread2: Sleeping, Thread3: Sleeping
00:12 - Thread1: Working keyword4, Thread2: Sleeping, Thread3: Wake up → keyword5
00:14 - Thread1: Working keyword4, Thread2: Wake up → queue empty, Thread3: Working keyword5
```

### 💡 **Đặc Điểm:**
- ✅ **Independent Sleep**: Mỗi thread có sleep time riêng
- ✅ **Random Timing**: Tránh pattern detection
- ✅ **Load Balancing**: Thread nào wake up trước lấy job tiếp theo
- ✅ **True Parallel**: Không block nhau

## 🧪 Cách Test & Tối Ưu

### 1. **Test Baseline:**
```
Cấu hình: Min=15, Max=25 (Conservative)
Quan sát: Success rate và thời gian hoàn thành
```

### 2. **Tối Ưu Dần:**
```
Nếu success rate > 90%: Giảm xuống Min=10, Max=20
Nếu success rate > 80%: Giảm xuống Min=8, Max=15  
Nếu success rate < 70%: Tăng lên Min=20, Max=30
```

### 3. **Monitor Logs:**
```
✅ Thread 1 found 5 URLs for: keyword1
⏳ Thread 1 waiting 12.3s...
❌ Thread 2 no results for: keyword2 (Rate limited?)
⏳ Thread 2 waiting 18.7s...
```

## 🎛️ GUI Usage

### **Cấu Hình:**
1. **Min Sleep**: Điều chỉnh spinbox (1-60s)
2. **Max Sleep**: Điều chỉnh spinbox (1-60s)
3. **Validation**: GUI sẽ kiểm tra Min ≤ Max

### **Log Messages:**
```
🚀 Worker thread 1 started (sleep: 8-15s)
⏰ Sleep time per thread: 8-15 seconds
⏳ Thread 1 waiting 12.3s...
⏳ Thread 2 waiting 9.7s...
```

## 📈 Optimization Strategy

### **Bước 1: Baseline Test**
- Sleep: 15-25s
- Threads: 2
- Keywords: 10 test keywords
- Đo success rate

### **Bước 2: Incremental Tuning**
```python
if success_rate >= 90%:
    reduce_sleep_time()  # Giảm 2-3s
elif success_rate < 70%:
    increase_sleep_time()  # Tăng 3-5s
```

### **Bước 3: Production Config**
- Chọn config có success rate 80-90%
- Balance giữa tốc độ và độ tin cậy
- Monitor và điều chỉnh theo thời gian

## ⚠️ Lưu Ý Quan Trọng

### **Rate Limiting:**
- Sleep quá thấp → 429 errors
- Sleep quá cao → Chậm không cần thiết
- Random range → Tránh pattern detection

### **Proxy Quality:**
- Proxy tốt → Sleep thấp hơn
- Proxy kém → Sleep cao hơn
- Không proxy → Sleep rất cao

### **Keyword Sensitivity:**
- Keywords thương mại → Sleep cao
- Keywords học thuật → Sleep thấp
- Keywords trending → Sleep cao

## 🎯 Best Practices

### ✅ **Nên:**
- Bắt đầu với config conservative
- Test với keywords ít nhạy cảm
- Monitor success rate liên tục
- Điều chỉnh dần dần
- Sử dụng random range

### ❌ **Không nên:**
- Bắt đầu với sleep quá thấp
- Ignore rate limiting warnings
- Sử dụng fixed sleep time
- Test với keywords nhạy cảm ngay
- Thay đổi config quá nhanh

Sleep time configuration giúp bạn tối ưu hóa hoàn hảo giữa tốc độ và độ tin cậy! ⚡
