#!/usr/bin/env python3
"""
Script để chạy lại những keywords thất bại
"""

def find_failed_keywords():
    """Tìm những keywords chưa có kết quả"""
    
    # Đọc tất cả keywords
    all_keywords = []
    try:
        with open('keyword.txt', 'r', encoding='utf-8') as f:
            all_keywords = [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"Lỗi đọc keyword.txt: {e}")
        return []
    
    # Đọc keywords đã thành công
    successful_keywords = set()
    try:
        with open('search_results.txt', 'r', encoding='utf-8') as f:
            for line in f:
                if '|' in line:
                    keyword = line.split('|')[0].strip()
                    if keyword:
                        successful_keywords.add(keyword)
    except Exception as e:
        print(f"Lỗi đọc search_results.txt: {e}")
        return []
    
    # Tìm keywords thất bại
    failed_keywords = []
    for keyword in all_keywords:
        if keyword not in successful_keywords:
            failed_keywords.append(keyword)
    
    return failed_keywords

def create_failed_keywords_file():
    """Tạo file chứa keywords thất bại"""
    failed_keywords = find_failed_keywords()
    
    if not failed_keywords:
        print("✅ Tất cả keywords đã thành công!")
        return
    
    # Ghi vào file mới
    with open('failed_keywords.txt', 'w', encoding='utf-8') as f:
        for keyword in failed_keywords:
            f.write(keyword + '\n')
    
    print(f"📝 Đã tạo file 'failed_keywords.txt' với {len(failed_keywords)} keywords thất bại")
    print(f"📊 Tỷ lệ thành công hiện tại: {len(find_successful_keywords())}/{len(read_all_keywords())} = {len(find_successful_keywords())/len(read_all_keywords())*100:.1f}%")
    
    # Hiển thị một vài keywords thất bại
    print("\n🔍 Một số keywords thất bại:")
    for i, keyword in enumerate(failed_keywords[:10]):
        print(f"  {i+1}. {keyword}")
    
    if len(failed_keywords) > 10:
        print(f"  ... và {len(failed_keywords) - 10} keywords khác")

def find_successful_keywords():
    """Đếm số keywords thành công"""
    successful_keywords = set()
    try:
        with open('search_results.txt', 'r', encoding='utf-8') as f:
            for line in f:
                if '|' in line:
                    keyword = line.split('|')[0].strip()
                    if keyword:
                        successful_keywords.add(keyword)
    except:
        pass
    return successful_keywords

def read_all_keywords():
    """Đọc tất cả keywords"""
    try:
        with open('keyword.txt', 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip()]
    except:
        return []

if __name__ == "__main__":
    print("🔍 Đang phân tích kết quả...")
    create_failed_keywords_file()
    
    failed = find_failed_keywords()
    if failed:
        print(f"\n💡 Để chạy lại những keywords thất bại:")
        print(f"1. Đổi tên file: keyword.txt -> keyword_backup.txt")
        print(f"2. Đổi tên file: failed_keywords.txt -> keyword.txt") 
        print(f"3. Chạy lại: python google_search.py")
        print(f"4. Sau đó gộp kết quả lại")
        
        print(f"\n⚙️ Hoặc sử dụng GUI:")
        print(f"1. Mở GUI: python google_search_gui.py")
        print(f"2. Chọn file: failed_keywords.txt làm Keywords File")
        print(f"3. Chọn file output khác: failed_results.txt")
        print(f"4. Giảm threads xuống 1, tăng delay")
        print(f"5. Chạy lại")
