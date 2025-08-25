#!/usr/bin/env python3

# Đọc keywords
with open('keyword.txt', 'r', encoding='utf-8') as f:
    keywords = [line.strip() for line in f if line.strip()]

print(f"Tổng keywords: {len(keywords)}")
print("First 5 keywords:")
for i, k in enumerate(keywords[:5]):
    print(f"  {i+1}. '{k}'")

# Đọc results
with open('search_results.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"\nTổng dòng trong results: {len(lines)}")

results = []
successful_keywords = set()

for i, line in enumerate(lines):
    line = line.strip()
    if line and '|' in line:
        keyword = line.split('|')[0].strip()
        results.append(line)
        successful_keywords.add(keyword)
        if i < 5:  # Show first 5
            print(f"  Line {i+1}: '{keyword}'")

print(f"\nKeywords có kết quả: {len(results)}")
print(f"Unique successful keywords: {len(successful_keywords)}")

# Tìm failed
failed = []
for keyword in keywords:
    if keyword not in successful_keywords:
        failed.append(keyword)

print(f"\nKeywords thất bại: {len(failed)}")
if failed:
    print("First 5 failed:")
    for i, k in enumerate(failed[:5]):
        print(f"  {i+1}. '{k}'")
