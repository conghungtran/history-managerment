#!/usr/bin/env python3

# Đếm keywords
with open('keyword.txt', 'r', encoding='utf-8') as f:
    keywords = [line.strip() for line in f if line.strip()]

# Đếm kết quả
with open('search_results.txt', 'r', encoding='utf-8') as f:
    results = [line.strip() for line in f if line.strip() and '|' in line]

print(f"📊 Thống kê kết quả:")
print(f"   Tổng keywords: {len(keywords)}")
print(f"   Keywords có kết quả: {len(results)}")
print(f"   Keywords thất bại: {len(keywords) - len(results)}")
print(f"   Tỷ lệ thành công: {len(results)/len(keywords)*100:.1f}%")

# Tìm keywords thất bại
print(f"\n🔍 Tìm keywords thất bại...")
successful = set()
for line in results:
    if '|' in line:
        keyword = line.split('|')[0].strip()
        successful.add(keyword)

failed = []
for keyword in keywords:
    if keyword not in successful:
        failed.append(keyword)

print(f"\n❌ {len(failed)} keywords thất bại:")
for i, keyword in enumerate(failed[:10]):
    print(f"   {i+1}. {keyword}")

if len(failed) > 10:
    print(f"   ... và {len(failed) - 10} keywords khác")

# Tạo file failed keywords
if failed:
    with open('failed_keywords.txt', 'w', encoding='utf-8') as f:
        for keyword in failed:
            f.write(keyword + '\n')
    print(f"\n✅ Đã tạo file 'failed_keywords.txt'")
else:
    print(f"\n🎉 Tất cả keywords đã thành công!")
