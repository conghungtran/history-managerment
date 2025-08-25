#!/usr/bin/env python3
"""
Test filtering function độc lập
"""

def read_keywords_with_filtering(filename):
    """Test function giống như trong GUI"""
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
                    print(f"🚫 Filtered line {line_num}: {original_line[:60]}...")
                else:
                    filtered_keywords.append(original_line)
        
        # Log filtering results
        if filtered_count > 0:
            print(f"📋 Total lines read: {len(all_lines)}")
            print(f"🚫 Filtered out {filtered_count} keywords containing '***'")
            print(f"✅ Active keywords: {len(filtered_keywords)}")
        else:
            print(f"📋 Read {len(filtered_keywords)} keywords (no filtering needed)")
        
        return filtered_keywords
        
    except FileNotFoundError:
        print(f"❌ File '{filename}' not found.")
        return []
    except Exception as e:
        print(f"❌ Error reading file '{filename}': {e}")
        return []

def test_filtering():
    """Test filtering với file demo"""
    print("🧪 Testing Keyword Filtering Function")
    print("=" * 50)
    
    # Test với file có filtering
    print("\n📁 Testing with filtering_test_keywords.txt:")
    keywords = read_keywords_with_filtering('filtering_test_keywords.txt')
    
    print(f"\n📊 Results:")
    print(f"Active keywords returned: {len(keywords)}")
    
    print(f"\n✅ Active keywords list:")
    for i, keyword in enumerate(keywords, 1):
        print(f"   {i:2d}. {keyword}")
    
    # Verify no *** in results
    has_asterisk = any("***" in k for k in keywords)
    print(f"\n🔍 Verification:")
    print(f"Any keywords with *** in results: {'❌ YES (ERROR!)' if has_asterisk else '✅ NO (CORRECT)'}")
    
    return keywords

if __name__ == "__main__":
    test_filtering()
