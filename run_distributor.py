#!/usr/bin/env python3
"""
Easy-to-use runner for Profile Data Distributor
Adjust configuration here and run
"""

from profile_data_distributor import ProfileDataDistributor
import os

def main():
    """Main runner with easy configuration"""
    
    print("🚀 PROFILE DATA DISTRIBUTOR")
    print("=" * 50)
    
    # ========================================
    # CONFIGURATION - ADJUST THESE VALUES
    # ========================================
    
    CONFIG = {
        # API Configuration
        "api_url": "http://127.0.0.1:19995/api/v3/profiles",
        
        # File Configuration  
        "results_file": "search_results.txt",
        
        # Distribution Configuration
        "lines_per_profile": 50,    # K value - how many lines per profile file
        "allow_duplicates": True,   # Can same line appear in multiple profile files?
    }
    
    # ========================================
    # DISPLAY CONFIGURATION
    # ========================================
    
    print("⚙️  Current Configuration:")
    print(f"   API URL: {CONFIG['api_url']}")
    print(f"   Results File: {CONFIG['results_file']}")
    print(f"   Lines per Profile (K): {CONFIG['lines_per_profile']}")
    print(f"   Allow Duplicates: {CONFIG['allow_duplicates']}")
    print()
    
    # ========================================
    # VALIDATION
    # ========================================
    
    # Check if results file exists
    if not os.path.exists(CONFIG['results_file']):
        print(f"❌ Results file not found: {CONFIG['results_file']}")
        print("   Please make sure the file exists before running.")
        return False
    
    # Count lines in results file
    try:
        with open(CONFIG['results_file'], 'r', encoding='utf-8') as f:
            total_lines = len([line for line in f if line.strip()])
        print(f"📄 Found {total_lines} lines in {CONFIG['results_file']}")
    except Exception as e:
        print(f"❌ Error reading {CONFIG['results_file']}: {e}")
        return False
    
    # ========================================
    # CONFIRMATION
    # ========================================
    
    print(f"\n❓ Ready to distribute data?")
    print(f"   This will create profile files in the current directory.")
    
    try:
        confirm = input("   Continue? (y/N): ").strip().lower()
        if confirm not in ['y', 'yes']:
            print("   Operation cancelled.")
            return False
    except KeyboardInterrupt:
        print("\n   Operation cancelled.")
        return False
    
    # ========================================
    # RUN DISTRIBUTION
    # ========================================
    
    print()
    distributor = ProfileDataDistributor(**CONFIG)
    success = distributor.run()
    
    # ========================================
    # RESULTS
    # ========================================
    
    if success:
        print("\n🎉 Distribution completed successfully!")
        
        # List created files
        profile_files = [f for f in os.listdir('.') if f.endswith('.txt') and f != CONFIG['results_file']]
        if profile_files:
            print(f"\n📁 Created {len(profile_files)} profile files:")
            for filename in sorted(profile_files)[:10]:  # Show first 10
                print(f"   {filename}")
            if len(profile_files) > 10:
                print(f"   ... and {len(profile_files) - 10} more files")
    else:
        print("\n❌ Distribution failed!")
        print("   Check the error messages above for details.")
    
    return success

def show_help():
    """Show help information"""
    print("📖 PROFILE DATA DISTRIBUTOR HELP")
    print("=" * 50)
    print()
    print("🎯 Purpose:")
    print("   Fetches browser profiles from API and distributes search results")
    print("   data randomly to individual profile files.")
    print()
    print("⚙️  Configuration (edit run_distributor.py):")
    print("   api_url: API endpoint URL")
    print("   results_file: Path to search results file")
    print("   lines_per_profile: Number of lines per profile file (K)")
    print("   allow_duplicates: Whether same line can appear in multiple files")
    print()
    print("📋 Process:")
    print("   1. Fetch profiles from API")
    print("   2. Read search results file")
    print("   3. Randomly distribute lines to profile files")
    print("   4. Create {profile_name}.txt files")
    print()
    print("🔧 Requirements:")
    print("   - API server running on specified URL")
    print("   - search_results.txt file exists")
    print("   - Write permissions in current directory")
    print()
    print("📝 Example Output Files:")
    print("   P-20250825-0001.txt")
    print("   P-20250825-0002.txt")
    print("   P-20250825-0003.txt")
    print("   ...")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] in ['--help', '-h', 'help']:
        show_help()
    else:
        main()
