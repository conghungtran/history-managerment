#!/usr/bin/env python3
"""
Test script for File Distributor functionality
Creates sample data and demonstrates the file distribution system
"""

import os
import random

def create_sample_search_results():
    """Create sample search results file for testing"""
    sample_results = [
        "Python programming tutorial|https://python.org|https://docs.python.org|https://realpython.com",
        "*** Machine learning basics|https://ml.org|https://scikit-learn.org",  # Filtered
        "Web scraping guide|https://scrapy.org|https://beautifulsoup.org|https://selenium.org",
        "Data analysis pandas|https://pandas.pydata.org|https://numpy.org|https://matplotlib.org",
        "JavaScript frameworks|https://reactjs.org|https://vuejs.org|https://angular.io",
        "*** Docker containers|https://docker.com|https://kubernetes.io",  # Filtered
        "Database design|https://postgresql.org|https://mysql.com|https://mongodb.com",
        "API development|https://fastapi.tiangolo.com|https://flask.palletsprojects.com",
        "Cloud computing AWS|https://aws.amazon.com|https://azure.microsoft.com",
        "DevOps practices|https://jenkins.io|https://gitlab.com|https://github.com",
        "Mobile app development|https://flutter.dev|https://reactnative.dev",
        "Cybersecurity basics|https://owasp.org|https://nist.gov|https://sans.org",
        "Blockchain technology|https://ethereum.org|https://bitcoin.org",
        "AI and neural networks|https://tensorflow.org|https://pytorch.org",
        "Game development|https://unity.com|https://unrealengine.com",
        "Frontend frameworks|https://svelte.dev|https://nextjs.org",
        "Backend development|https://nodejs.org|https://django.org",
        "Testing frameworks|https://jest.io|https://pytest.org",
        "Version control|https://git-scm.com|https://github.com",
        "Deployment tools|https://docker.com|https://heroku.com",
        "Machine learning libraries|https://scikit-learn.org|https://pandas.pydata.org",
        "Data visualization|https://matplotlib.org|https://plotly.com",
        "Web development|https://developer.mozilla.org|https://w3schools.com",
        "Software architecture|https://martinfowler.com|https://clean-architecture.com",
        "Microservices patterns|https://microservices.io|https://spring.io"
    ]
    
    filename = "search_results.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        for line in sample_results:
            f.write(line + '\n')
    
    active_lines = [l for l in sample_results if '***' not in l]
    filtered_lines = [l for l in sample_results if '***' in l]
    
    print(f"📄 Created {filename} with {len(sample_results)} lines")
    print(f"   Active lines: {len(active_lines)}")
    print(f"   Filtered lines: {len(filtered_lines)}")
    
    return filename, sample_results

def test_file_distribution(num_files=5, lines_per_file=3, allow_duplicates=True):
    """Test file distribution logic"""
    print(f"\n🧪 Testing File Distribution")
    print(f"=" * 50)
    print(f"Settings: N={num_files}, K={lines_per_file}, Duplicates={allow_duplicates}")
    
    # Read results file
    with open('search_results.txt', 'r', encoding='utf-8') as f:
        all_lines = [line.strip() for line in f if line.strip()]
    
    print(f"📊 Available lines: {len(all_lines)}")
    
    # Validate feasibility
    if not allow_duplicates:
        total_needed = num_files * lines_per_file
        if total_needed > len(all_lines):
            print(f"⚠️  Warning: Need {total_needed} lines but only have {len(all_lines)}")
            lines_per_file = max(1, len(all_lines) // num_files)
            print(f"   Reducing to {lines_per_file} lines per file")
    
    used_lines = set() if not allow_duplicates else None
    created_files = []
    
    # Create user files
    for i in range(1, num_files + 1):
        filename = f"user_{i}.txt"
        
        # Select random lines for this file
        if allow_duplicates:
            # With replacement - can reuse lines
            selected_lines = random.sample(all_lines, min(lines_per_file, len(all_lines)))
        else:
            # Without replacement - each line used only once
            available_lines = [line for line in all_lines if line not in used_lines]
            
            if len(available_lines) < lines_per_file:
                print(f"⚠️  Only {len(available_lines)} lines available for {filename}")
                selected_lines = available_lines
            else:
                selected_lines = random.sample(available_lines, lines_per_file)
            
            # Mark lines as used
            used_lines.update(selected_lines)
        
        # Write file
        with open(filename, 'w', encoding='utf-8') as f:
            for line in selected_lines:
                f.write(line + '\n')
        
        created_files.append(filename)
        print(f"✅ Created {filename} with {len(selected_lines)} lines")
    
    return created_files

def verify_distribution(created_files):
    """Verify the distribution results"""
    print(f"\n🔍 Verifying Distribution Results")
    print(f"=" * 50)
    
    all_distributed_lines = []
    
    for filename in created_files:
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                lines = [line.strip() for line in f if line.strip()]
            
            print(f"📁 {filename}: {len(lines)} lines")
            
            # Show first line as sample
            if lines:
                sample = lines[0][:60] + "..." if len(lines[0]) > 60 else lines[0]
                print(f"   Sample: {sample}")
            
            all_distributed_lines.extend(lines)
        else:
            print(f"❌ {filename}: File not found!")
    
    # Check for duplicates
    unique_lines = set(all_distributed_lines)
    duplicate_count = len(all_distributed_lines) - len(unique_lines)
    
    print(f"\n📊 Distribution Summary:")
    print(f"   Total lines distributed: {len(all_distributed_lines)}")
    print(f"   Unique lines: {len(unique_lines)}")
    print(f"   Duplicate occurrences: {duplicate_count}")
    
    return len(all_distributed_lines), len(unique_lines), duplicate_count

def cleanup_test_files(created_files):
    """Clean up test files"""
    print(f"\n🧹 Cleaning up test files...")
    
    for filename in created_files:
        if os.path.exists(filename):
            os.remove(filename)
            print(f"🗑️  Removed {filename}")

def demonstrate_scenarios():
    """Demonstrate different distribution scenarios"""
    print(f"\n📋 DISTRIBUTION SCENARIOS")
    print("=" * 60)
    
    scenarios = [
        ("Small test", 3, 2, True),
        ("Medium with duplicates", 5, 4, True),
        ("Medium without duplicates", 5, 4, False),
        ("Large test", 10, 3, True)
    ]
    
    for name, n, k, duplicates in scenarios:
        print(f"\n🎯 Scenario: {name}")
        print(f"   N={n} files, K={k} lines per file, Duplicates={duplicates}")
        
        try:
            created_files = test_file_distribution(n, k, duplicates)
            total_lines, unique_lines, duplicate_count = verify_distribution(created_files)
            
            print(f"   Result: ✅ Success")
            print(f"   Files created: {len(created_files)}")
            print(f"   Total distributed: {total_lines}")
            
            cleanup_test_files(created_files)
            
        except Exception as e:
            print(f"   Result: ❌ Error - {e}")

def show_gui_instructions():
    """Show instructions for using the GUI"""
    print(f"\n📖 GUI USAGE INSTRUCTIONS")
    print("=" * 60)
    
    print(f"\n🎯 File Distributor Tab:")
    print(f"1. Set 'Number of files (N)': How many user files to create")
    print(f"2. Set 'Lines per file (K)': How many lines each file gets")
    print(f"3. Choose 'Allow duplicates': Whether same line can appear in multiple files")
    print(f"4. Click 'Validate Settings' to check feasibility")
    print(f"5. Click 'Distribute Data' to create the files")
    
    print(f"\n⚙️  Recommended Settings for Testing:")
    print(f"   - Number of files: 5")
    print(f"   - Lines per file: 3-5")
    print(f"   - Allow duplicates: ✓ (easier for testing)")
    
    print(f"\n📁 Expected Output Files:")
    print(f"   user_1.txt")
    print(f"   user_2.txt")
    print(f"   user_3.txt")
    print(f"   user_4.txt")
    print(f"   user_5.txt")
    
    print(f"\n🔍 Verification:")
    print(f"   - Check Distribution Log for progress")
    print(f"   - Look for created user_*.txt files")
    print(f"   - Each file should have K lines from search_results.txt")

def main():
    """Main test function"""
    print("🧪 FILE DISTRIBUTOR TEST")
    print("=" * 60)
    
    try:
        # Step 1: Create sample data
        results_file, sample_data = create_sample_search_results()
        
        # Step 2: Demonstrate scenarios
        demonstrate_scenarios()
        
        # Step 3: Show GUI instructions
        show_gui_instructions()
        
        print(f"\n✅ Test completed successfully!")
        print(f"📄 Sample data file: {results_file}")
        print(f"🚀 Ready to test GUI File Distributor tab")
        
    except Exception as e:
        print(f"❌ Test error: {e}")

if __name__ == "__main__":
    main()
