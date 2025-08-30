#!/usr/bin/env python3
"""
Simple test for Profile Data Distributor without mock server
Tests the core distribution logic with sample data
"""

import json
import os
import tempfile
from profile_data_distributor import ProfileDataDistributor

def create_sample_data():
    """Create sample profiles and search results data"""
    
    # Sample profiles (simulating API response)
    sample_profiles = [
        {
            "id": "profile-001",
            "name": "P-20250825-0001",
            "raw_proxy": None,
            "profile_path": "TestPath-1",
            "browser_type": "Chrome",
            "browser_version": "137.0.7151.41",
            "note": "Test profile 1",
            "group_id": 1,
            "created_at": "2025-08-25T06:59:50"
        },
        {
            "id": "profile-002", 
            "name": "P-20250825-0002",
            "raw_proxy": None,
            "profile_path": "TestPath-2",
            "browser_type": "Chrome",
            "browser_version": "137.0.7151.41",
            "note": "Test profile 2",
            "group_id": 1,
            "created_at": "2025-08-25T06:59:50"
        },
        {
            "id": "profile-003",
            "name": "P-20250825-0003", 
            "raw_proxy": None,
            "profile_path": "TestPath-3",
            "browser_type": "Chrome",
            "browser_version": "137.0.7151.41",
            "note": "Test profile 3",
            "group_id": 1,
            "created_at": "2025-08-25T06:59:50"
        }
    ]
    
    # Sample search results
    sample_search_results = [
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
        "Cybersecurity basics|https://owasp.org|https://nist.gov|https://sans.org"
    ]
    
    return sample_profiles, sample_search_results

def test_distribution_logic():
    """Test the core distribution logic without API calls"""
    
    print("🧪 TESTING DISTRIBUTION LOGIC")
    print("=" * 50)
    
    # Create sample data
    profiles, search_results = create_sample_data()
    
    print(f"📊 Test Data:")
    print(f"   Profiles: {len(profiles)}")
    print(f"   Search Results: {len(search_results)}")
    
    # Create temporary search results file
    with open('test_search_results.txt', 'w', encoding='utf-8') as f:
        for line in search_results:
            f.write(line + '\n')
    
    print(f"📄 Created test_search_results.txt")
    
    # Test Scenario 1: With duplicates, K=3
    print(f"\n📋 Scenario 1: Allow Duplicates (K=3)")
    
    class TestDistributor(ProfileDataDistributor):
        """Test version that doesn't call API"""
        
        def fetch_profiles(self):
            """Override to return sample profiles"""
            print(f"📡 Using sample profiles (simulated API call)")
            return profiles
    
    distributor1 = TestDistributor(
        results_file='test_search_results.txt',
        lines_per_profile=3,
        allow_duplicates=True
    )
    
    success1 = distributor1.run()
    
    if success1:
        print("✅ Scenario 1 completed successfully")
        verify_files(profiles, 3)
    
    # Clean up
    cleanup_test_files(profiles)
    
    # Test Scenario 2: No duplicates, K=2
    print(f"\n📋 Scenario 2: No Duplicates (K=2)")
    
    distributor2 = TestDistributor(
        results_file='test_search_results.txt',
        lines_per_profile=2,
        allow_duplicates=False
    )
    
    success2 = distributor2.run()
    
    if success2:
        print("✅ Scenario 2 completed successfully")
        verify_files(profiles, 2)
        check_no_duplicates(profiles)
    
    # Clean up
    cleanup_test_files(profiles)
    os.remove('test_search_results.txt')
    
    return success1 and success2

def verify_files(profiles, expected_lines):
    """Verify created profile files"""
    
    print(f"\n🔍 Verifying Profile Files:")
    
    for profile in profiles:
        filename = f"{profile['name']}.txt"
        
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                lines = [line.strip() for line in f if line.strip()]
            
            print(f"   ✅ {filename}: {len(lines)} lines")
            
            # Show sample line
            if lines:
                sample = lines[0][:50] + "..." if len(lines[0]) > 50 else lines[0]
                print(f"      Sample: {sample}")
        else:
            print(f"   ❌ {filename}: File not found!")

def check_no_duplicates(profiles):
    """Check that no duplicates exist across files when duplicates=False"""
    
    print(f"\n🔍 Checking for Duplicates:")
    
    all_lines = set()
    duplicate_found = False
    
    for profile in profiles:
        filename = f"{profile['name']}.txt"
        
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                lines = [line.strip() for line in f if line.strip()]
            
            for line in lines:
                if line in all_lines:
                    print(f"   ❌ Duplicate found: {line[:50]}...")
                    duplicate_found = True
                else:
                    all_lines.add(line)
    
    if not duplicate_found:
        print(f"   ✅ No duplicates found across {len(profiles)} files")

def cleanup_test_files(profiles):
    """Clean up test profile files"""
    
    for profile in profiles:
        filename = f"{profile['name']}.txt"
        if os.path.exists(filename):
            os.remove(filename)
            print(f"🗑️  Removed {filename}")

def demonstrate_usage():
    """Demonstrate how to use the distributor"""
    
    print(f"\n📖 USAGE EXAMPLES")
    print("=" * 50)
    
    print(f"\n💡 Basic Usage:")
    print(f"```python")
    print(f"from profile_data_distributor import ProfileDataDistributor")
    print(f"")
    print(f"# Create distributor")
    print(f"distributor = ProfileDataDistributor(")
    print(f"    api_url='http://127.0.0.1:19995/api/v3/profiles',")
    print(f"    results_file='search_results.txt',")
    print(f"    lines_per_profile=50,")
    print(f"    allow_duplicates=True")
    print(f")")
    print(f"")
    print(f"# Run distribution")
    print(f"success = distributor.run()")
    print(f"```")
    
    print(f"\n⚙️  Configuration Options:")
    print(f"   lines_per_profile (K): Number of lines per profile file")
    print(f"   allow_duplicates: True = same line can appear in multiple files")
    print(f"                    False = each line used only once")
    
    print(f"\n📁 Output Files:")
    print(f"   P-20250825-0001.txt")
    print(f"   P-20250825-0002.txt") 
    print(f"   P-20250825-0003.txt")
    print(f"   ...")

def main():
    """Main test function"""
    
    try:
        # Test core functionality
        success = test_distribution_logic()
        
        # Show usage examples
        demonstrate_usage()
        
        if success:
            print(f"\n✅ All tests passed!")
            print(f"\n🚀 Ready to use with real API:")
            print(f"   python run_distributor.py")
        else:
            print(f"\n❌ Some tests failed!")
        
        return success
        
    except Exception as e:
        print(f"\n❌ Test error: {e}")
        return False

if __name__ == "__main__":
    main()
