import requests
import json

def check_repo_activity():
    owner = "mahadrehmann"
    repo = "Autogen-Agents"
    
    print(f"Checking repository activity for {owner}/{repo}...")
    
    # Check repository info
    r = requests.get(f'https://api.github.com/repos/{owner}/{repo}')
    if r.status_code == 200:
        repo_info = r.json()
        print(f"\nRepository: {repo_info['full_name']}")
        print(f"Description: {repo_info.get('description', 'No description')}")
        print(f"Language: {repo_info.get('language', 'Not specified')}")
        print(f"Stars: {repo_info['stargazers_count']}")
        print(f"Forks: {repo_info['forks_count']}")
        print(f"Last updated: {repo_info['updated_at']}")
    
    # Check recent commits
    r = requests.get(f'https://api.github.com/repos/{owner}/{repo}/commits')
    if r.status_code == 200:
        commits = r.json()
        print(f"\nFound {len(commits)} recent commits:")
        for i, commit in enumerate(commits[:5]):
            print(f"{i+1}. {commit['commit']['message']} - {commit['commit']['author']['name']}")
    
    # Check issues
    r = requests.get(f'https://api.github.com/repos/{owner}/{repo}/issues')
    if r.status_code == 200:
        issues = r.json()
        print(f"\nFound {len(issues)} issues:")
        for issue in issues[:5]:
            print(f"Issue #{issue['number']}: {issue['title']} - State: {issue['state']}")
    
    # Check branches
    r = requests.get(f'https://api.github.com/repos/{owner}/{repo}/branches')
    if r.status_code == 200:
        branches = r.json()
        print(f"\nFound {len(branches)} branches:")
        for branch in branches:
            print(f"- {branch['name']}")

if __name__ == "__main__":
    check_repo_activity()
