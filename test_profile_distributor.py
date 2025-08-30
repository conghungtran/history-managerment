#!/usr/bin/env python3
"""
Test script for Profile Data Distributor
Creates mock API server and tests the distribution functionality
"""

import json
import threading
import time
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import os

class MockAPIHandler(BaseHTTPRequestHandler):
    """Mock API server handler for testing"""
    
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == "/api/v3/profiles":
            self.handle_profiles_request(parsed_path)
        else:
            self.send_error(404, "Not Found")
    
    def handle_profiles_request(self, parsed_path):
        """Handle profiles API request"""
        # Parse query parameters
        query_params = parse_qs(parsed_path.query)
        page = int(query_params.get('page', [1])[0])
        page_size = int(query_params.get('page_size', [50])[0])
        
        # Mock profile data
        all_profiles = [
            {
                "id": f"profile-{i:04d}",
                "name": f"P-20250825-{i:04d}",
                "raw_proxy": None,
                "profile_path": f"TestPath-{i}",
                "browser_type": "Chrome",
                "browser_version": "137.0.7151.41",
                "note": f"Test profile {i}",
                "group_id": 1,
                "created_at": "2025-08-25T06:59:50"
            }
            for i in range(1, 6)  # Create 5 test profiles
        ]
        
        # Pagination logic
        start_idx = (page - 1) * page_size
        end_idx = start_idx + page_size
        page_profiles = all_profiles[start_idx:end_idx]
        
        total_profiles = len(all_profiles)
        total_pages = (total_profiles + page_size - 1) // page_size
        
        response_data = {
            "success": True,
            "data": page_profiles,
            "pagination": {
                "total": total_profiles,
                "page": page,
                "page_size": page_size,
                "total_page": total_pages
            },
            "message": "OK"
        }
        
        # Send response
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(response_data).encode())
    
    def log_message(self, format, *args):
        """Suppress default logging"""
        pass

def start_mock_server():
    """Start mock API server in background thread"""
    server = HTTPServer(('127.0.0.1', 19995), MockAPIHandler)
    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()
    print("🖥️  Mock API server started on http://127.0.0.1:19995")
    return server

def create_test_search_results():
    """Create test search results file"""
    test_data = [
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
        "Game development|https://unity.com|https://unrealengine.com"
    ]
    
    with open('search_results.txt', 'w', encoding='utf-8') as f:
        for line in test_data:
            f.write(line + '\n')
    
    print(f"📄 Created test search_results.txt with {len(test_data)} lines")
    return test_data

def test_distribution_scenarios():
    """Test different distribution scenarios"""
    from profile_data_distributor import ProfileDataDistributor
    
    print("\n🧪 Testing Distribution Scenarios")
    print("=" * 50)
    
    # Scenario 1: With duplicates allowed
    print("\n📋 Scenario 1: Allow Duplicates (K=3)")
    distributor1 = ProfileDataDistributor(
        lines_per_profile=3,
        allow_duplicates=True
    )
    success1 = distributor1.run()
    
    if success1:
        print("✅ Scenario 1 completed successfully")
    
    # Clean up files
    cleanup_profile_files()
    
    # Scenario 2: No duplicates
    print("\n📋 Scenario 2: No Duplicates (K=2)")
    distributor2 = ProfileDataDistributor(
        lines_per_profile=2,
        allow_duplicates=False
    )
    success2 = distributor2.run()
    
    if success2:
        print("✅ Scenario 2 completed successfully")
    
    return success1 and success2

def cleanup_profile_files():
    """Clean up generated profile files"""
    for filename in os.listdir('.'):
        if filename.startswith('P-20250825-') and filename.endswith('.txt'):
            os.remove(filename)
            print(f"🗑️  Removed {filename}")

def verify_distribution():
    """Verify the distribution results"""
    print("\n🔍 Verifying Distribution Results")
    print("=" * 50)
    
    profile_files = [f for f in os.listdir('.') if f.startswith('P-20250825-') and f.endswith('.txt')]
    
    if not profile_files:
        print("❌ No profile files found!")
        return False
    
    print(f"📁 Found {len(profile_files)} profile files:")
    
    total_lines = 0
    for filename in sorted(profile_files):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                lines = [line.strip() for line in f if line.strip()]
            
            print(f"   {filename}: {len(lines)} lines")
            total_lines += len(lines)
            
            # Show first line as sample
            if lines:
                sample = lines[0][:60] + "..." if len(lines[0]) > 60 else lines[0]
                print(f"      Sample: {sample}")
        
        except Exception as e:
            print(f"   ❌ Error reading {filename}: {e}")
            return False
    
    print(f"\n📊 Total lines distributed: {total_lines}")
    return True

def main():
    """Main test function"""
    print("🧪 PROFILE DATA DISTRIBUTOR TEST")
    print("=" * 60)
    
    try:
        # Step 1: Start mock API server
        server = start_mock_server()
        time.sleep(1)  # Give server time to start
        
        # Step 2: Create test data
        test_data = create_test_search_results()
        
        # Step 3: Test distribution
        success = test_distribution_scenarios()
        
        # Step 4: Verify results
        if success:
            verify_distribution()
        
        # Step 5: Cleanup
        print(f"\n🧹 Cleaning up...")
        cleanup_profile_files()
        
        if success:
            print("\n✅ All tests passed!")
        else:
            print("\n❌ Some tests failed!")
        
        return success
        
    except KeyboardInterrupt:
        print("\n⏹️  Test interrupted by user")
        return False
    except Exception as e:
        print(f"\n❌ Test error: {e}")
        return False

if __name__ == "__main__":
    main()
