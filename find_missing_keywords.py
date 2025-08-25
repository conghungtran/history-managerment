#!/usr/bin/env python3
"""
Tìm những keywords bị thiếu và tạo file để chạy lại
"""

def main():
    # Đọc tất cả keywords
    with open('keyword.txt', 'r', encoding='utf-8') as f:
        all_keywords = [line.strip() for line in f if line.strip()]
    
    # Đọc keywords đã có kết quả
    successful_keywords = set()
    try:
        with open('search_results.txt', 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and '|' in line:
                    keyword = line.split('|')[0].strip()
                    successful_keywords.add(keyword)
    except FileNotFoundError:
        print("Không tìm thấy file search_results.txt")
        return
    
    # Tìm keywords bị thiếu
    missing_keywords = []
    for keyword in all_keywords:
        if keyword not in successful_keywords:
            missing_keywords.append(keyword)
    
    print(f"📊 Thống kê:")
    print(f"   Tổng keywords: {len(all_keywords)}")
    print(f"   Đã có kết quả: {len(successful_keywords)}")
    print(f"   Còn thiếu: {len(missing_keywords)}")
    print(f"   Tỷ lệ hoàn thành: {len(successful_keywords)/len(all_keywords)*100:.1f}%")
    
    if missing_keywords:
        # Tạo file keywords bị thiếu
        with open('missing_keywords.txt', 'w', encoding='utf-8') as f:
            for keyword in missing_keywords:
                f.write(keyword + '\n')
        
        print(f"\n✅ Đã tạo file 'missing_keywords.txt' với {len(missing_keywords)} keywords")
        
        print(f"\n❌ Một số keywords bị thiếu:")
        for i, keyword in enumerate(missing_keywords[:10]):
            print(f"   {i+1}. {keyword}")
        
        if len(missing_keywords) > 10:
            print(f"   ... và {len(missing_keywords) - 10} keywords khác")
        
        print(f"\n💡 Để chạy lại những keywords bị thiếu:")
        print(f"1. Sử dụng GUI: python google_search_gui.py")
        print(f"2. Chọn Keywords File: missing_keywords.txt")
        print(f"3. Chọn Output File: missing_results.txt")
        print(f"4. Giảm threads xuống 1")
        print(f"5. Tắt test mode")
        print(f"6. Chạy")
        
        print(f"\n🔧 Hoặc chỉnh sửa script:")
        print(f"1. Đổi tên: keyword.txt -> keyword_backup.txt")
        print(f"2. Đổi tên: missing_keywords.txt -> keyword.txt")
        print(f"3. Chạy: python google_search.py")
        print(f"4. Sau đó gộp kết quả")
        
    else:
        print(f"\n🎉 Tất cả keywords đã có kết quả!")

if __name__ == "__main__":
    main()
