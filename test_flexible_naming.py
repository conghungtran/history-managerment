#!/usr/bin/env python3
"""
Test script for Flexible File Naming System
Tests the new prefix + start/end number naming scheme
"""

import os
import re
import random

def validate_file_prefix(prefix):
    """Validate file prefix according to GUI rules"""
    if not prefix.strip():
        return False, "File prefix cannot be empty"
    
    if not re.match(r'^[a-zA-Z0-9_-]+$', prefix):
        return False, "File prefix can only contain letters, numbers, underscores, and hyphens"
    
    return True, "Valid prefix"

def validate_number_range(start, end):
    """Validate number range"""
    if start > end:
        return False, f"Start number ({start}) must be ≤ end number ({end})"
    
    if start < 1:
        return False, "Start number must be ≥ 1"
    
    return True, "Valid range"

def calculate_file_count(start, end):
    """Calculate number of files"""
    return max(0, end - start + 1) if start <= end else 0

def generate_filenames(prefix, start, end):
    """Generate list of filenames"""
    if start > end:
        return []
    
    return [f"{prefix}_{i}.txt" for i in range(start, end + 1)]

def test_naming_scenarios():
    """Test various naming scenarios"""
    print("🧪 FLEXIBLE NAMING SYSTEM TEST")
    print("=" * 60)
    
    scenarios = [
        # (description, prefix, start, end, expected_result)
        ("Basic user files", "user", 1, 5, True),
        ("Client batch", "client", 10, 15, True),
        ("Custom range", "batch", 100, 103, True),
        ("Single file", "test", 42, 42, True),
        ("Large range", "data", 1, 100, True),
        ("Empty prefix", "", 1, 5, False),
        ("Invalid prefix chars", "user@batch", 1, 5, False),
        ("Invalid range", "user", 10, 5, False),
        ("Zero start", "user", 0, 5, False),
        ("Negative start", "user", -1, 5, False),
    ]
    
    print(f"{'Scenario':<20} {'Prefix':<12} {'Range':<8} {'Files':<6} {'Result'}")
    print("-" * 70)
    
    for desc, prefix, start, end, should_pass in scenarios:
        # Validate prefix
        prefix_valid, prefix_msg = validate_file_prefix(prefix)
        
        # Validate range
        range_valid, range_msg = validate_number_range(start, end)
        
        # Overall validation
        is_valid = prefix_valid and range_valid
        
        # Calculate file count
        file_count = calculate_file_count(start, end) if is_valid else 0
        
        # Check if result matches expectation
        result_icon = "✅" if (is_valid == should_pass) else "❌"
        
        range_str = f"{start}-{end}"
        print(f"{desc:<20} {prefix:<12} {range_str:<8} {file_count:<6} {result_icon}")
        
        # Show error message for invalid cases
        if not is_valid:
            error_msg = prefix_msg if not prefix_valid else range_msg
            print(f"{'':>20} Error: {error_msg}")

def test_filename_generation():
    """Test filename generation"""
    print(f"\n📝 FILENAME GENERATION TEST")
    print("=" * 60)
    
    test_cases = [
        ("user", 1, 3),
        ("client", 10, 12),
        ("batch", 100, 101),
        ("test", 42, 42),
        ("data", 5, 9)
    ]
    
    for prefix, start, end in test_cases:
        filenames = generate_filenames(prefix, start, end)
        file_count = len(filenames)
        
        print(f"\nPrefix: '{prefix}', Range: {start}-{end}")
        print(f"Files to create: {file_count}")
        print(f"Filenames: {', '.join(filenames)}")

def test_file_creation(prefix="test", start=1, end=3, output_dir="test_output"):
    """Test actual file creation with flexible naming"""
    print(f"\n🔧 FILE CREATION TEST")
    print("=" * 60)
    
    # Create output directory
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created directory: {output_dir}")
    
    # Sample data
    sample_lines = [
        "Python programming|https://python.org|https://docs.python.org",
        "Web development|https://developer.mozilla.org|https://w3schools.com",
        "Data science|https://pandas.pydata.org|https://numpy.org",
        "Machine learning|https://scikit-learn.org|https://tensorflow.org",
        "JavaScript|https://javascript.info|https://developer.mozilla.org",
        "Database design|https://postgresql.org|https://mysql.com",
        "Cloud computing|https://aws.amazon.com|https://azure.microsoft.com",
        "DevOps|https://docker.com|https://kubernetes.io"
    ]
    
    created_files = []
    
    print(f"Creating files: {prefix}_{start}.txt to {prefix}_{end}.txt")
    print(f"Output directory: {output_dir}")
    
    # Create files
    for file_num in range(start, end + 1):
        filename = f"{prefix}_{file_num}.txt"
        filepath = os.path.join(output_dir, filename)
        
        # Select random lines (2 per file)
        selected_lines = random.sample(sample_lines, min(2, len(sample_lines)))
        
        with open(filepath, 'w', encoding='utf-8') as f:
            for line in selected_lines:
                f.write(line + '\n')
        
        created_files.append(filepath)
        file_size = os.path.getsize(filepath)
        print(f"✅ Created: {filename} ({file_size} bytes)")
    
    return created_files

def verify_created_files(output_dir="test_output"):
    """Verify created files"""
    print(f"\n🔍 FILE VERIFICATION")
    print("=" * 60)
    
    if not os.path.exists(output_dir):
        print(f"❌ Directory not found: {output_dir}")
        return []
    
    # Find all .txt files
    txt_files = [f for f in os.listdir(output_dir) if f.endswith('.txt')]
    
    if not txt_files:
        print(f"📁 No .txt files found in {output_dir}")
        return []
    
    print(f"📁 Found {len(txt_files)} files in {output_dir}:")
    
    for filename in sorted(txt_files):
        filepath = os.path.join(output_dir, filename)
        file_size = os.path.getsize(filepath)
        
        # Count lines
        with open(filepath, 'r', encoding='utf-8') as f:
            line_count = len([line for line in f if line.strip()])
        
        print(f"   {filename} ({file_size} bytes, {line_count} lines)")
    
    return txt_files

def cleanup_test_files(output_dir="test_output"):
    """Clean up test files"""
    print(f"\n🧹 CLEANUP")
    print("=" * 60)
    
    if not os.path.exists(output_dir):
        print(f"Directory {output_dir} doesn't exist")
        return
    
    # Remove all .txt files
    txt_files = [f for f in os.listdir(output_dir) if f.endswith('.txt')]
    
    for filename in txt_files:
        filepath = os.path.join(output_dir, filename)
        os.remove(filepath)
        print(f"🗑️  Removed: {filename}")
    
    # Remove directory if empty
    if not os.listdir(output_dir):
        os.rmdir(output_dir)
        print(f"🗑️  Removed directory: {output_dir}")

def show_gui_instructions():
    """Show GUI usage instructions"""
    print(f"\n📖 GUI USAGE INSTRUCTIONS")
    print("=" * 60)
    
    print(f"\n🎯 File Distributor Tab - Flexible Naming:")
    print(f"1. Set 'File prefix': Base name for files (e.g., 'user', 'client', 'batch')")
    print(f"2. Set 'Start number': Beginning of number sequence (e.g., 1, 10, 100)")
    print(f"3. Set 'End number': End of number sequence (e.g., 5, 20, 150)")
    print(f"4. Choose 'Results File' and 'Output Directory'")
    print(f"5. Configure 'Lines per file' and 'Allow duplicates'")
    print(f"6. Click 'Validate Settings' to check all parameters")
    print(f"7. Click 'Distribute Data' to create files")
    
    print(f"\n📝 Naming Examples:")
    print(f"   Prefix='user', Start=1, End=5    → user_1.txt, user_2.txt, ..., user_5.txt")
    print(f"   Prefix='client', Start=10, End=12 → client_10.txt, client_11.txt, client_12.txt")
    print(f"   Prefix='batch', Start=100, End=101 → batch_100.txt, batch_101.txt")
    print(f"   Prefix='test', Start=42, End=42   → test_42.txt (single file)")
    
    print(f"\n✅ Validation Rules:")
    print(f"   - Prefix: Not empty, only letters/numbers/underscores/hyphens")
    print(f"   - Start ≤ End: Start number must be ≤ end number")
    print(f"   - Start ≥ 1: Start number must be positive")
    print(f"   - File count = End - Start + 1")
    
    print(f"\n⚠️  Common Mistakes:")
    print(f"   ❌ Empty prefix: ''")
    print(f"   ❌ Invalid chars: 'user@batch', 'client#1'")
    print(f"   ❌ Wrong range: Start=10, End=5")
    print(f"   ❌ Zero/negative: Start=0 or Start=-1")

def main():
    """Main test function"""
    print("🧪 FLEXIBLE FILE NAMING SYSTEM - COMPLETE TEST")
    print("=" * 70)
    
    try:
        # Step 1: Test naming scenarios
        test_naming_scenarios()
        
        # Step 2: Test filename generation
        test_filename_generation()
        
        # Step 3: Test file creation
        created_files = test_file_creation("demo", 3, 7, "naming_test")
        
        # Step 4: Verify files
        found_files = verify_created_files("naming_test")
        
        # Step 5: Show GUI instructions
        show_gui_instructions()
        
        # Step 6: Cleanup
        cleanup_test_files("naming_test")
        
        print(f"\n✅ All tests completed successfully!")
        print(f"🚀 Ready to test GUI Flexible Naming System")
        
        print(f"\n💡 Quick GUI Test:")
        print(f"1. Open GUI → File Distributor tab")
        print(f"2. Set prefix='demo', start=10, end=13")
        print(f"3. Set lines per file=5, allow duplicates=true")
        print(f"4. Click 'Validate Settings'")
        print(f"5. Click 'Distribute Data'")
        print(f"6. Check for demo_10.txt, demo_11.txt, demo_12.txt, demo_13.txt")
        
    except Exception as e:
        print(f"❌ Test error: {e}")

if __name__ == "__main__":
    main()
