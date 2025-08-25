#!/usr/bin/env python3
"""
Tạo file chứa 76 keywords đầu bị thiếu
"""

# Đọc tất cả keywords
with open('keyword.txt', 'r', encoding='utf-8') as f:
    all_keywords = [line.strip() for line in f if line.strip()]

# Lấy 76 keywords đầu (từ 0 đến 75)
missing_keywords = all_keywords[:76]

# Tạo file
with open('missing_keywords.txt', 'w', encoding='utf-8') as f:
    for keyword in missing_keywords:
        f.write(keyword + '\n')

print(f"✅ Đã tạo file 'missing_keywords.txt' với {len(missing_keywords)} keywords đầu")
print(f"📊 Phân tích:")
print(f"   Keywords 1-76: BỊ THIẾU (sẽ chạy lại)")
print(f"   Keywords 77-114: ĐÃ CÓ (38 keywords)")
print(f"   Tổng: 114 keywords")

print(f"\n🔍 Một số keywords sẽ chạy lại:")
for i, keyword in enumerate(missing_keywords[:10]):
    print(f"   {i+1}. {keyword}")

print(f"\n💡 Cách chạy lại:")
print(f"1. Mở GUI: python google_search_gui.py")
print(f"2. Keywords File: missing_keywords.txt")
print(f"3. Output File: missing_results.txt")
print(f"4. Threads: 1")
print(f"5. Test mode: TẮT")
print(f"6. Chạy và đợi hoàn thành")
print(f"7. Sau đó gộp missing_results.txt + search_results.txt")
