#!/usr/bin/env python3
"""
Test GUI with Mock API Server
Starts a mock API server and demonstrates the Profile Distributor functionality
"""

import json
import threading
import time
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

class MockAPIHandler(BaseHTTPRequestHandler):
    """Mock API server handler for testing Profile Distributor"""
    
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == "/api/v3/profiles":
            self.handle_profiles_request(parsed_path)
        else:
            self.send_error(404, "Not Found")
    
    def handle_profiles_request(self, parsed_path):
        """Handle profiles API request with pagination"""
        try:
            # Parse query parameters
            query_params = parse_qs(parsed_path.query)
            page = int(query_params.get('page', [1])[0])
            page_size = int(query_params.get('page_size', [50])[0])
            
            # Mock profile data - create more realistic profiles
            all_profiles = []
            for i in range(1, 8):  # Create 7 test profiles
                profile = {
                    "id": f"a494c6ae-472b-4411-a722-39b18f39d5b{i:02d}",
                    "name": f"P-20250825-{i:04d}",
                    "raw_proxy": None if i % 2 == 0 else f"proxy{i}.example.com:8080",
                    "profile_path": f"Av0vZluyIp-{i:02d}082025",
                    "browser_type": "Chrome" if i % 2 == 0 else "Firefox",
                    "browser_version": "137.0.7151.41" if i % 2 == 0 else "131.0.3",
                    "note": f"Test profile {i}" if i % 3 == 0 else None,
                    "group_id": (i % 3) + 1,
                    "created_at": f"2025-08-25T{6 + i}:59:50"
                }
                all_profiles.append(profile)
            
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
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(response_data, indent=2).encode())
            
            # Log request
            print(f"📡 API Request: page={page}, page_size={page_size}")
            print(f"📊 Returned {len(page_profiles)} profiles (total: {total_profiles})")
            
        except Exception as e:
            print(f"❌ API Error: {e}")
            self.send_error(500, f"Internal Server Error: {e}")
    
    def log_message(self, format, *args):
        """Custom logging"""
        print(f"🌐 {format % args}")

def start_mock_api_server(port=19995):
    """Start mock API server"""
    try:
        server = HTTPServer(('127.0.0.1', port), MockAPIHandler)
        server_thread = threading.Thread(target=server.serve_forever, daemon=True)
        server_thread.start()
        print(f"🖥️  Mock API server started on http://127.0.0.1:{port}")
        print(f"📋 Endpoint: http://127.0.0.1:{port}/api/v3/profiles")
        return server
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"⚠️  Port {port} already in use. API server may already be running.")
            return None
        else:
            print(f"❌ Failed to start API server: {e}")
            return None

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
        "Deployment tools|https://docker.com|https://heroku.com"
    ]
    
    filename = "search_results.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        for line in sample_results:
            f.write(line + '\n')
    
    print(f"📄 Created {filename} with {len(sample_results)} lines")
    print(f"   Active lines: {len([l for l in sample_results if '***' not in l])}")
    print(f"   Filtered lines: {len([l for l in sample_results if '***' in l])}")
    
    return filename

def show_usage_instructions():
    """Show instructions for using the GUI"""
    print(f"\n📖 GUI USAGE INSTRUCTIONS")
    print("=" * 50)
    
    print(f"\n🎯 Profile Distributor Tab:")
    print(f"1. Click 'Test API Connection' to verify API is working")
    print(f"2. Adjust settings:")
    print(f"   - Lines per profile (K): How many lines each profile gets")
    print(f"   - Allow duplicates: Whether same line can appear in multiple files")
    print(f"3. Click 'Load Data' to fetch profiles and read results file")
    print(f"4. Click 'Distribute Data' to create profile files")
    
    print(f"\n⚙️  Recommended Settings for Testing:")
    print(f"   - Lines per profile: 3-5 (small for testing)")
    print(f"   - Allow duplicates: ✓ (easier for testing)")
    
    print(f"\n📁 Expected Output:")
    print(f"   P-20250825-0001.txt")
    print(f"   P-20250825-0002.txt")
    print(f"   P-20250825-0003.txt")
    print(f"   ... (7 files total)")
    
    print(f"\n🔍 Verification:")
    print(f"   - Check Distribution Log for progress")
    print(f"   - Look for created .txt files in current directory")
    print(f"   - Each file should have K lines from search_results.txt")

def main():
    """Main function to set up test environment"""
    print("🧪 GUI + PROFILE DISTRIBUTOR TEST SETUP")
    print("=" * 60)
    
    try:
        # Step 1: Start mock API server
        server = start_mock_api_server()
        if server:
            time.sleep(1)  # Give server time to start
        
        # Step 2: Create sample data
        results_file = create_sample_search_results()
        
        # Step 3: Show instructions
        show_usage_instructions()
        
        print(f"\n🚀 Ready to test!")
        print(f"   1. The mock API server is running")
        print(f"   2. Sample search_results.txt is created")
        print(f"   3. GUI should be open with Profile Distributor tab")
        
        print(f"\n⏹️  Press Ctrl+C to stop the mock API server")
        
        # Keep server running
        if server:
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print(f"\n🛑 Stopping mock API server...")
                server.shutdown()
                print(f"✅ Mock API server stopped")
        
    except Exception as e:
        print(f"❌ Setup error: {e}")

if __name__ == "__main__":
    main()
