#!/usr/bin/env python3
"""
Test script for Output Directory functionality
Creates test directories and demonstrates the output directory selection
"""

import os
import shutil

def create_test_directories():
    """Create test directories for output"""
    test_dirs = [
        "output_test",
        "user_files",
        "distribution_output",
        "test_folder"
    ]
    
    created_dirs = []
    
    for dir_name in test_dirs:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
            created_dirs.append(dir_name)
            print(f"📁 Created directory: {dir_name}")
        else:
            print(f"📁 Directory already exists: {dir_name}")
    
    return test_dirs

def test_file_creation_in_directory(output_dir, num_files=3):
    """Test creating files in specified directory"""
    print(f"\n🧪 Testing file creation in: {output_dir}")
    
    if not os.path.exists(output_dir):
        print(f"❌ Directory not found: {output_dir}")
        return False
    
    # Create sample files
    sample_lines = [
        "Python programming|https://python.org|https://docs.python.org",
        "Web development|https://developer.mozilla.org|https://w3schools.com",
        "Data science|https://pandas.pydata.org|https://numpy.org",
        "Machine learning|https://scikit-learn.org|https://tensorflow.org",
        "JavaScript|https://javascript.info|https://developer.mozilla.org"
    ]
    
    created_files = []
    
    for i in range(1, num_files + 1):
        filename = f"user_{i}.txt"
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            # Write 2 random lines per file
            import random
            selected_lines = random.sample(sample_lines, min(2, len(sample_lines)))
            for line in selected_lines:
                f.write(line + '\n')
        
        created_files.append(filepath)
        print(f"✅ Created: {filepath}")
    
    return created_files

def verify_files_in_directory(output_dir):
    """Verify files exist in the specified directory"""
    print(f"\n🔍 Verifying files in: {output_dir}")
    
    if not os.path.exists(output_dir):
        print(f"❌ Directory not found: {output_dir}")
        return []
    
    user_files = [f for f in os.listdir(output_dir) if f.startswith('user_') and f.endswith('.txt')]
    
    if user_files:
        print(f"📁 Found {len(user_files)} user files:")
        for filename in sorted(user_files):
            filepath = os.path.join(output_dir, filename)
            file_size = os.path.getsize(filepath)
            print(f"   {filename} ({file_size} bytes)")
    else:
        print(f"📁 No user files found in directory")
    
    return user_files

def cleanup_test_files(directories):
    """Clean up test files and directories"""
    print(f"\n🧹 Cleaning up test files...")
    
    for dir_name in directories:
        if os.path.exists(dir_name):
            # Remove all user_*.txt files in directory
            user_files = [f for f in os.listdir(dir_name) if f.startswith('user_') and f.endswith('.txt')]
            for filename in user_files:
                filepath = os.path.join(dir_name, filename)
                os.remove(filepath)
                print(f"🗑️  Removed: {filepath}")
            
            # Remove directory if empty
            if not os.listdir(dir_name):
                os.rmdir(dir_name)
                print(f"🗑️  Removed directory: {dir_name}")

def demonstrate_directory_scenarios():
    """Demonstrate different directory scenarios"""
    print(f"\n📋 DIRECTORY SCENARIOS")
    print("=" * 60)
    
    # Create test directories
    test_dirs = create_test_directories()
    
    # Test each directory
    for dir_name in test_dirs:
        print(f"\n🎯 Testing directory: {dir_name}")
        
        # Create files
        created_files = test_file_creation_in_directory(dir_name, 3)
        
        # Verify files
        found_files = verify_files_in_directory(dir_name)
        
        if len(created_files) == len(found_files):
            print(f"   Result: ✅ Success - {len(found_files)} files created and verified")
        else:
            print(f"   Result: ❌ Mismatch - Created {len(created_files)}, Found {len(found_files)}")
    
    return test_dirs

def show_gui_instructions():
    """Show instructions for using the output directory feature"""
    print(f"\n📖 GUI OUTPUT DIRECTORY INSTRUCTIONS")
    print("=" * 60)
    
    print(f"\n🎯 File Distributor Tab - Output Directory:")
    print(f"1. Set 'Number of files (N)': How many user files to create")
    print(f"2. Choose 'Results File': Source data file (search_results.txt)")
    print(f"3. Select 'Output Directory': Where to save user files")
    print(f"   - Click 'Browse' button next to Output Directory field")
    print(f"   - Choose existing folder or create new one")
    print(f"   - Default is current directory ('.')")
    print(f"4. Configure other settings (Lines per file, Allow duplicates)")
    print(f"5. Click 'Validate Settings' to check all paths")
    print(f"6. Click 'Distribute Data' to create files in chosen directory")
    
    print(f"\n📁 Directory Options:")
    print(f"   - Current directory: '.' (default)")
    print(f"   - Specific folder: 'C:\\Users\\username\\Documents\\output'")
    print(f"   - Relative path: 'output_folder'")
    print(f"   - Network path: '\\\\server\\share\\folder'")
    
    print(f"\n✅ Benefits:")
    print(f"   - Organize output files in specific folders")
    print(f"   - Keep different distributions separate")
    print(f"   - Easy file management and cleanup")
    print(f"   - Avoid cluttering current directory")
    
    print(f"\n⚠️  Important Notes:")
    print(f"   - Directory must exist before distribution")
    print(f"   - Must have write permissions to directory")
    print(f"   - Files will overwrite if same names exist")
    print(f"   - Use different directories for different runs")

def show_validation_examples():
    """Show validation examples"""
    print(f"\n🔍 VALIDATION EXAMPLES")
    print("=" * 60)
    
    examples = [
        ("Valid directory", "output_test", "✅ Directory exists and writable"),
        ("Current directory", ".", "✅ Always valid"),
        ("Non-existent", "nonexistent_folder", "❌ Directory not found"),
        ("File instead of dir", "search_results.txt", "❌ Path is not a directory"),
        ("No permissions", "C:\\Windows\\System32", "❌ No write permissions")
    ]
    
    print(f"{'Directory Path':<20} {'Status':<15} {'Result'}")
    print(f"-" * 60)
    
    for desc, path, result in examples:
        print(f"{desc:<20} {path:<15} {result}")

def main():
    """Main test function"""
    print("🧪 OUTPUT DIRECTORY TEST")
    print("=" * 60)
    
    try:
        # Step 1: Demonstrate directory scenarios
        test_dirs = demonstrate_directory_scenarios()
        
        # Step 2: Show GUI instructions
        show_gui_instructions()
        
        # Step 3: Show validation examples
        show_validation_examples()
        
        # Step 4: Cleanup
        cleanup_test_files(test_dirs)
        
        print(f"\n✅ Test completed successfully!")
        print(f"🚀 Ready to test GUI Output Directory feature")
        
        print(f"\n💡 Quick Test Steps:")
        print(f"1. Open GUI → File Distributor tab")
        print(f"2. Click 'Browse' next to Output Directory")
        print(f"3. Create or select a folder")
        print(f"4. Set N=3, K=5, enable duplicates")
        print(f"5. Click 'Validate Settings'")
        print(f"6. Click 'Distribute Data'")
        print(f"7. Check chosen folder for user_1.txt, user_2.txt, user_3.txt")
        
    except Exception as e:
        print(f"❌ Test error: {e}")

if __name__ == "__main__":
    main()
