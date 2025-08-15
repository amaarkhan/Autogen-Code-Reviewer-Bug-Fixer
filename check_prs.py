import requests
import json

try:
    r = requests.get('https://api.github.com/repos/mahadrehmann/Autogen-Agents/pulls?state=all')
    print(f"Status Code: {r.status_code}")
    
    if r.status_code == 200:
        data = r.json()
        print(f"Found {len(data)} pull requests")
        
        if len(data) == 0:
            print("No pull requests found in this repository.")
        else:
            print("\nAvailable pull requests:")
            for pr in data[:10]:  # Show first 10 PRs
                print(f"PR #{pr['number']}: {pr['title']} - State: {pr['state']}")
    else:
        print(f"Error: {r.text}")
        
except Exception as e:
    print(f"Error: {e}")
