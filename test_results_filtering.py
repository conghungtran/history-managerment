#!/usr/bin/env python3
"""
Test script để demo filtering với search_results.txt đã có markers
"""

def test_results_filtering():
    """Test filtering với search_results.txt"""
    print("🧪 Testing Results File Filtering")
    print("=" * 50)
    
    filename = 'search_results.txt'
    
    try:
        all_lines = []
        filtered_keywords = []
        filtered_count = 0
        
        with open(filename, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                original_line = line.strip()
                if not original_line:  # Skip empty lines
                    continue
                
                all_lines.append(original_line)
                
                # Check if line contains "***" anywhere
                if "***" in original_line:
                    filtered_count += 1
                    print(f"🚫 Filtered line {line_num}: {original_line[:80]}...")
                else:
                    filtered_keywords.append(original_line)
        
        # Log filtering results
        print(f"\n📊 Filtering Results:")
        print(f"📋 Total lines read: {len(all_lines)}")
        print(f"🚫 Filtered out {filtered_count} lines containing '***'")
        print(f"✅ Active lines: {len(filtered_keywords)}")
        
        # Show filtering patterns
        print(f"\n🔍 Filtering Patterns Found:")
        patterns = {
            'starts_with': 0,
            'ends_with': 0,
            'middle': 0,
            'multiple': 0
        }
        
        for line in all_lines:
            if "***" in line:
                if line.startswith("***"):
                    patterns['starts_with'] += 1
                if line.endswith("***"):
                    patterns['ends_with'] += 1
                if "***" in line[3:-3]:  # Middle (not start/end)
                    patterns['middle'] += 1
                if line.count("***") > 1:
                    patterns['multiple'] += 1
        
        for pattern, count in patterns.items():
            if count > 0:
                print(f"   {pattern.replace('_', ' ').title()}: {count} lines")
        
        return filtered_keywords
        
    except FileNotFoundError:
        print(f"❌ File '{filename}' not found.")
        return []
    except Exception as e:
        print(f"❌ Error reading file '{filename}': {e}")
        return []

def show_filtering_examples():
    """Hiển thị examples của filtering patterns"""
    print(f"\n📝 Filtering Examples Added:")
    print("=" * 50)
    
    examples = [
        ("Line 2", "*** jira board quick filters...", "Starts with ***"),
        ("Line 5", "*** mornin run route lakefront...", "Starts with ***"),
        ("Line 7", "omg why is amplitude lagging events right now ***", "Ends with ***"),
        ("Line 9", "apple *** notes vs notion...", "*** in middle"),
        ("Line 16", "*** left calf tight after run...", "Starts with ***"),
        ("Line 22", "quick crockpot dinners *** chicago...", "*** in middle"),
        ("Line 371", "warehouse club split membership worth it ***", "Ends with ***"),
        ("Line 376", "*** best budget cookbook 2025 edition ***", "Both start and end")
    ]
    
    for line_info, example, pattern in examples:
        print(f"   {line_info}: {example[:60]}... ({pattern})")

def demonstrate_reuse_scenario():
    """Demo scenario sử dụng results file làm input"""
    print(f"\n🔄 Reuse Scenario:")
    print("=" * 50)
    
    print(f"📋 Workflow:")
    print(f"1. Chạy search với keyword.txt → tạo search_results.txt")
    print(f"2. Thêm *** markers vào search_results.txt cho keywords không muốn")
    print(f"3. Sử dụng search_results.txt làm input file mới:")
    print(f"   - Keywords File: search_results.txt")
    print(f"   - GUI sẽ extract keywords từ format 'keyword|url1|url2|...'")
    print(f"   - Filtered keywords (có ***) sẽ bị skip")
    print(f"   - Chỉ active keywords được re-search")
    
    print(f"\n💡 Use Cases:")
    print(f"- Re-search keywords với settings khác")
    print(f"- Update results cho một subset keywords")
    print(f"- A/B test với filtered vs unfiltered keywords")
    print(f"- Incremental search (disable đã xong, search mới)")

def create_demo_input_file():
    """Tạo file demo từ results để test làm input"""
    print(f"\n📁 Creating Demo Input File:")
    print("=" * 50)
    
    # Extract keywords từ search_results.txt
    keywords_extracted = []
    
    try:
        with open('search_results.txt', 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and '|' in line:
                    keyword = line.split('|')[0]
                    keywords_extracted.append(keyword)
        
        # Lấy 10 keywords đầu làm demo
        demo_keywords = keywords_extracted[:10]
        
        with open('demo_results_as_input.txt', 'w', encoding='utf-8') as f:
            for keyword in demo_keywords:
                f.write(keyword + '\n')
        
        print(f"✅ Created 'demo_results_as_input.txt' with {len(demo_keywords)} keywords")
        print(f"📊 Includes {sum(1 for k in demo_keywords if '***' in k)} filtered keywords")
        
        print(f"\n🧪 Test this file in GUI:")
        print(f"   Keywords File: demo_results_as_input.txt")
        print(f"   → Filtered keywords sẽ bị skip")
        
    except Exception as e:
        print(f"❌ Error creating demo file: {e}")

if __name__ == "__main__":
    print("🚫 RESULTS FILE FILTERING TEST")
    print("=" * 60)
    
    test_results_filtering()
    show_filtering_examples()
    demonstrate_reuse_scenario()
    create_demo_input_file()
    
    print(f"\n🎯 Summary:")
    print(f"✅ Added *** markers to search_results.txt")
    print(f"✅ Demonstrated various filtering patterns")
    print(f"✅ Showed reuse scenario workflow")
    print(f"✅ Created demo input file for testing")
    
    print(f"\n💡 Next Steps:")
    print(f"1. Use search_results.txt as Keywords File in GUI")
    print(f"2. Observe filtering in action")
    print(f"3. Compare active vs filtered keywords")
    print(f"4. Test with demo_results_as_input.txt")
