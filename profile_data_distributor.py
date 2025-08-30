#!/usr/bin/env python3
"""
Profile Data Distributor
Fetches browser profiles from API and distributes search results data randomly to each profile.
"""

import requests
import json
import random
import os
from typing import List, Dict, Any, Optional

class ProfileDataDistributor:
    def __init__(self, api_url: str = "http://127.0.0.1:19995/api/v3/profiles", 
                 results_file: str = "search_results.txt",
                 lines_per_profile: int = 50,
                 allow_duplicates: bool = True):
        """
        Initialize the distributor.
        
        Args:
            api_url: API endpoint URL
            results_file: Path to search results file
            lines_per_profile: Number of lines (K) per profile file
            allow_duplicates: Whether same line can appear in multiple profile files
        """
        self.api_url = api_url
        self.results_file = results_file
        self.lines_per_profile = lines_per_profile
        self.allow_duplicates = allow_duplicates
        
    def fetch_profiles(self) -> Optional[List[Dict[str, Any]]]:
        """
        Fetch browser profiles from API with pagination support.
        
        Returns:
            List of profile dictionaries or None if error
        """
        try:
            all_profiles = []
            page = 1
            
            while True:
                print(f"📡 Fetching profiles page {page}...")
                
                # Make API request with pagination
                params = {"page": page, "page_size": 50}
                response = requests.get(self.api_url, params=params, timeout=10)
                response.raise_for_status()
                
                data = response.json()
                
                # Validate response structure
                if not data.get("success", False):
                    print(f"❌ API returned success=false: {data.get('message', 'Unknown error')}")
                    return None
                
                profiles = data.get("data", [])
                if not profiles:
                    break
                
                all_profiles.extend(profiles)
                print(f"✅ Found {len(profiles)} profiles on page {page}")
                
                # Check if there are more pages
                pagination = data.get("pagination", {})
                current_page = pagination.get("page", page)
                total_pages = pagination.get("total_page", 1)
                
                if current_page >= total_pages:
                    break
                
                page += 1
            
            print(f"📊 Total profiles fetched: {len(all_profiles)}")
            return all_profiles
            
        except requests.exceptions.ConnectionError:
            print(f"❌ Connection error: Cannot connect to {self.api_url}")
            print("   Make sure the API server is running on 127.0.0.1:19995")
            return None
        except requests.exceptions.Timeout:
            print(f"❌ Timeout error: API request took too long")
            return None
        except requests.exceptions.HTTPError as e:
            print(f"❌ HTTP error: {e}")
            return None
        except json.JSONDecodeError:
            print(f"❌ Invalid JSON response from API")
            return None
        except Exception as e:
            print(f"❌ Unexpected error fetching profiles: {e}")
            return None
    
    def read_search_results(self) -> Optional[List[str]]:
        """
        Read all lines from search results file.
        
        Returns:
            List of lines or None if error
        """
        try:
            with open(self.results_file, 'r', encoding='utf-8') as f:
                lines = [line.strip() for line in f if line.strip()]
            
            print(f"📄 Read {len(lines)} lines from {self.results_file}")
            return lines
            
        except FileNotFoundError:
            print(f"❌ File not found: {self.results_file}")
            return None
        except Exception as e:
            print(f"❌ Error reading {self.results_file}: {e}")
            return None
    
    def distribute_data(self, profiles: List[Dict[str, Any]], search_lines: List[str]) -> bool:
        """
        Distribute search results data to profile files.
        
        Args:
            profiles: List of profile dictionaries
            search_lines: List of search result lines
            
        Returns:
            True if successful, False otherwise
        """
        try:
            total_lines = len(search_lines)
            total_profiles = len(profiles)
            
            print(f"🎯 Distributing {total_lines} lines to {total_profiles} profiles")
            print(f"📊 {self.lines_per_profile} lines per profile")
            print(f"🔄 Duplicates allowed: {self.allow_duplicates}")
            
            # Check if we have enough data
            if not self.allow_duplicates:
                total_needed = total_profiles * self.lines_per_profile
                if total_needed > total_lines:
                    print(f"⚠️  Warning: Need {total_needed} lines but only have {total_lines}")
                    print(f"   Reducing lines per profile to {total_lines // total_profiles}")
                    self.lines_per_profile = max(1, total_lines // total_profiles)
            
            used_lines = set() if not self.allow_duplicates else None
            
            for i, profile in enumerate(profiles, 1):
                profile_name = profile.get("name", f"profile_{i}")
                profile_id = profile.get("id", "unknown")
                
                print(f"📝 Processing profile {i}/{total_profiles}: {profile_name}")
                
                # Select random lines for this profile
                if self.allow_duplicates:
                    # With replacement - can reuse lines
                    selected_lines = random.sample(search_lines, 
                                                 min(self.lines_per_profile, total_lines))
                else:
                    # Without replacement - each line used only once
                    available_lines = [line for line in search_lines if line not in used_lines]
                    
                    if len(available_lines) < self.lines_per_profile:
                        print(f"⚠️  Only {len(available_lines)} lines available for {profile_name}")
                        selected_lines = available_lines
                    else:
                        selected_lines = random.sample(available_lines, self.lines_per_profile)
                    
                    # Mark lines as used
                    used_lines.update(selected_lines)
                
                # Create profile file
                filename = f"{profile_name}.txt"
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        for line in selected_lines:
                            f.write(line + '\n')
                    
                    print(f"✅ Created {filename} with {len(selected_lines)} lines")
                    
                except Exception as e:
                    print(f"❌ Error creating {filename}: {e}")
                    return False
            
            print(f"🎉 Successfully distributed data to {total_profiles} profile files!")
            return True
            
        except Exception as e:
            print(f"❌ Error during data distribution: {e}")
            return False
    
    def run(self) -> bool:
        """
        Run the complete data distribution process.
        
        Returns:
            True if successful, False otherwise
        """
        print("🚀 Starting Profile Data Distribution")
        print("=" * 50)
        
        # Step 1: Fetch profiles from API
        profiles = self.fetch_profiles()
        if not profiles:
            return False
        
        # Step 2: Read search results
        search_lines = self.read_search_results()
        if not search_lines:
            return False
        
        # Step 3: Distribute data
        success = self.distribute_data(profiles, search_lines)
        
        if success:
            print("\n🎯 Distribution Summary:")
            print(f"   Profiles processed: {len(profiles)}")
            print(f"   Lines per profile: {self.lines_per_profile}")
            print(f"   Total lines distributed: {len(profiles) * self.lines_per_profile}")
            print(f"   Duplicates allowed: {self.allow_duplicates}")
        
        return success

def main():
    """Main function with configuration options."""
    
    # Configuration - Adjust these values as needed
    CONFIG = {
        "api_url": "http://127.0.0.1:19995/api/v3/profiles",
        "results_file": "search_results.txt",
        "lines_per_profile": 50,  # K value - adjust as needed
        "allow_duplicates": True   # Set to False for unique distribution
    }
    
    print("⚙️  Configuration:")
    for key, value in CONFIG.items():
        print(f"   {key}: {value}")
    print()
    
    # Create and run distributor
    distributor = ProfileDataDistributor(**CONFIG)
    success = distributor.run()
    
    if success:
        print("\n✅ Profile data distribution completed successfully!")
    else:
        print("\n❌ Profile data distribution failed!")
    
    return success

if __name__ == "__main__":
    main()
