#!/usr/bin/env python3
"""
Test script để demo sleep time configuration
"""

import time

def create_sleep_test_keywords():
    """Tạo keywords nhỏ để test sleep configuration"""
    test_keywords = [
        "Python tutorial",
        "JavaScript guide", 
        "React framework",
        "Node.js backend",
        "Database design"
    ]
    
    with open('sleep_test_keywords.txt', 'w', encoding='utf-8') as f:
        for keyword in test_keywords:
            f.write(keyword + '\n')
    
    print(f"✅ Đã tạo file 'sleep_test_keywords.txt' với {len(test_keywords)} keywords")
    return test_keywords

def explain_sleep_configuration():
    """Giải thích cấu hình sleep time"""
    print(f"\n⏰ Sleep Time Configuration:")
    print(f"=" * 60)
    
    print(f"\n🔧 Các Tham Số:")
    print(f"- Min Sleep: Thời gian sleep tối thiểu (giây)")
    print(f"- Max Sleep: Thời gian sleep tối đa (giây)")
    print(f"- Random Range: Mỗi thread sẽ sleep random trong khoảng [min, max]")
    
    print(f"\n📊 Ví Dụ Cấu Hình:")
    configs = [
        ("Conservative", 15, 25, "Chậm nhưng an toàn, ít bị rate limit"),
        ("Balanced", 8, 15, "Cân bằng tốc độ và độ an toàn (mặc định)"),
        ("Aggressive", 3, 8, "Nhanh nhưng có thể bị rate limit"),
        ("Very Fast", 1, 3, "Rất nhanh, nguy cơ cao bị block")
    ]
    
    for name, min_sleep, max_sleep, desc in configs:
        print(f"  {name:12}: {min_sleep:2d}-{max_sleep:2d}s - {desc}")

def simulate_sleep_impact():
    """Mô phỏng tác động của sleep time"""
    print(f"\n🚀 Tác Động Của Sleep Time (5 keywords, 3 threads):")
    print(f"=" * 60)
    
    scenarios = [
        ("Conservative", 15, 25, 20),  # avg sleep
        ("Balanced", 8, 15, 11.5),     # avg sleep  
        ("Aggressive", 3, 8, 5.5),     # avg sleep
        ("Very Fast", 1, 3, 2)         # avg sleep
    ]
    
    print(f"{'Config':<12} {'Sleep Range':<12} {'Avg Sleep':<10} {'Est. Time':<12} {'Risk'}")
    print(f"-" * 60)
    
    for name, min_s, max_s, avg_s, in scenarios:
        # Estimate time: (keywords / threads) * (search_time + avg_sleep)
        est_time = (5 / 3) * (5 + avg_s)  # 5s search time + avg sleep
        risk = "Low" if avg_s >= 15 else "Medium" if avg_s >= 8 else "High" if avg_s >= 3 else "Very High"
        print(f"{name:<12} {min_s:2d}-{max_s:2d}s{'':<6} {avg_s:4.1f}s{'':<4} {est_time:5.1f}s{'':<6} {risk}")

def demonstrate_parallel_sleep():
    """Demo parallel sleep behavior"""
    print(f"\n🔄 Parallel Sleep Behavior:")
    print(f"=" * 60)
    
    print(f"\n📝 Timeline với 3 threads (sleep: 5-10s):")
    timeline = [
        "00:00 - Thread1: Start keyword1, Thread2: Start keyword2, Thread3: Start keyword3",
        "00:03 - Thread1: Finish keyword1, sleep 7s, Thread2: Still working, Thread3: Still working",
        "00:05 - Thread1: Sleeping, Thread2: Finish keyword2, sleep 9s, Thread3: Still working",
        "00:07 - Thread1: Sleeping, Thread2: Sleeping, Thread3: Finish keyword3, sleep 5s",
        "00:10 - Thread1: Wake up, start keyword4, Thread2: Sleeping, Thread3: Sleeping",
        "00:12 - Thread1: Working keyword4, Thread2: Sleeping, Thread3: Wake up, start keyword5",
        "00:14 - Thread1: Working keyword4, Thread2: Wake up, queue empty, Thread3: Working keyword5",
        "00:16 - All keywords processed!"
    ]
    
    for event in timeline:
        print(f"   {event}")
    
    print(f"\n💡 Lưu Ý:")
    print(f"- Mỗi thread có sleep time độc lập")
    print(f"- Thread nào wake up trước sẽ lấy keyword tiếp theo")
    print(f"- Sleep time ngẫu nhiên giúp tránh pattern detection")

def recommend_sleep_settings():
    """Khuyến nghị cấu hình sleep"""
    print(f"\n💡 Khuyến Nghị Cấu Hình:")
    print(f"=" * 60)
    
    recommendations = [
        ("Lần đầu test", "15-25s", "An toàn, ít bị block"),
        ("Proxy chất lượng cao", "8-15s", "Cân bằng tốc độ/an toàn"),
        ("Proxy nhiều, đa dạng", "5-12s", "Nhanh hơn với proxy tốt"),
        ("Không có proxy", "20-30s", "Bắt buộc phải chậm"),
        ("Keywords nhạy cảm", "25-40s", "Rất thận trọng"),
        ("Test nhanh", "3-8s", "Chỉ để test, có thể bị block")
    ]
    
    print(f"{'Tình Huống':<20} {'Sleep Range':<12} {'Mô Tả'}")
    print(f"-" * 60)
    
    for situation, sleep_range, description in recommendations:
        print(f"{situation:<20} {sleep_range:<12} {description}")

def test_instructions():
    """Hướng dẫn test sleep configuration"""
    print(f"\n🧪 Cách Test Sleep Configuration:")
    print(f"=" * 60)
    
    print(f"\n1. 🚀 Chạy GUI:")
    print(f"   python google_search_gui.py")
    
    print(f"\n2. ⚙️ Cấu hình Test:")
    print(f"   - Keywords File: sleep_test_keywords.txt")
    print(f"   - Output File: sleep_test_results.txt")
    print(f"   - Threads: 2")
    print(f"   - Results per keyword: 3")
    print(f"   - Sleep Min: 5")
    print(f"   - Sleep Max: 10")
    print(f"   - Test mode: TẮT")
    
    print(f"\n3. 👀 Quan sát Log:")
    print(f"   - 'Worker thread 1 started (sleep: 5-10s)'")
    print(f"   - 'Thread 1 waiting 7.3s...'")
    print(f"   - 'Thread 2 waiting 9.1s...'")
    print(f"   - Thời gian sleep khác nhau cho mỗi thread")
    
    print(f"\n4. 📊 So Sánh Configs:")
    print(f"   - Test với 15-25s: Chậm nhưng an toàn")
    print(f"   - Test với 3-8s: Nhanh nhưng có thể bị block")
    print(f"   - Test với 1-3s: Rất nhanh, nguy cơ cao")
    
    print(f"\n5. 🎯 Tìm Config Tối Ưu:")
    print(f"   - Bắt đầu với 15-25s")
    print(f"   - Nếu success rate cao, giảm dần")
    print(f"   - Nếu bị nhiều lỗi 429, tăng lên")
    print(f"   - Mục tiêu: Balance giữa tốc độ và success rate")

if __name__ == "__main__":
    print("⏰ SLEEP TIME CONFIGURATION DEMO")
    print("=" * 60)
    
    create_sleep_test_keywords()
    explain_sleep_configuration()
    simulate_sleep_impact()
    demonstrate_parallel_sleep()
    recommend_sleep_settings()
    test_instructions()
    
    print(f"\n🎯 Mục Tiêu:")
    print(f"✅ Tùy chỉnh sleep time phù hợp với tình huống")
    print(f"✅ Cân bằng giữa tốc độ và tỷ lệ thành công")
    print(f"✅ Tránh rate limiting từ Google")
    print(f"✅ Tối ưu hóa hiệu suất cho từng loại proxy")
    
    print(f"\n⚠️ Lưu Ý Quan Trọng:")
    print(f"- Sleep time quá thấp → Bị rate limit")
    print(f"- Sleep time quá cao → Chậm không cần thiết")
    print(f"- Random range giúp tránh pattern detection")
    print(f"- Mỗi thread có sleep độc lập → True parallel")
