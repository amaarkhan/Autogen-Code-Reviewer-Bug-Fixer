#!/usr/bin/env python3
"""
Script to find active repositories with open pull requests for testing the AI Code Reviewer
"""

import requests
import json
from datetime import datetime

def find_popular_repos_with_prs():
    """Find popular repositories with recent pull requests"""
    
    print("🔍 Finding active repositories with pull requests...")
    print("=" * 60)
    
    # Search for popular Python repositories with recent activity
    search_queries = [
        "language:python stars:>1000 pushed:>2024-01-01",
        "language:javascript stars:>500 pushed:>2024-01-01", 
        "language:typescript stars:>500 pushed:>2024-01-01",
        "language:go stars:>500 pushed:>2024-01-01"
    ]
    
    active_repos = []
    
    for query in search_queries:
        print(f"\n🔍 Searching: {query}")
        
        try:
            # Search GitHub repositories
            r = requests.get(
                "https://api.github.com/search/repositories",
                params={
                    "q": query,
                    "sort": "updated",
                    "order": "desc",
                    "per_page": 5
                }
            )
            
            if r.status_code == 200:
                repos = r.json()["items"]
                
                for repo in repos:
                    owner = repo["owner"]["login"]
                    name = repo["name"]
                    
                    # Check for open pull requests
                    pr_r = requests.get(f"https://api.github.com/repos/{owner}/{name}/pulls?state=open&per_page=5")
                    
                    if pr_r.status_code == 200:
                        prs = pr_r.json()
                        
                        if len(prs) > 0:
                            active_repos.append({
                                "owner": owner,
                                "name": name,
                                "description": repo.get("description", "No description"),
                                "language": repo.get("language", "Unknown"),
                                "stars": repo["stargazers_count"],
                                "open_prs": len(prs),
                                "prs": prs[:3]  # Show first 3 PRs
                            })
                            
            else:
                print(f"❌ Error searching repositories: {r.status_code}")
                
        except Exception as e:
            print(f"❌ Error: {e}")
    
    return active_repos

def display_repos(repos):
    """Display found repositories in a nice format"""
    
    print(f"\n🎯 Found {len(repos)} active repositories:")
    print("=" * 60)
    
    for i, repo in enumerate(repos, 1):
        print(f"\n{i}. 📦 {repo['owner']}/{repo['name']}")
        print(f"   🌟 Stars: {repo['stars']:,}")
        print(f"   📝 Language: {repo['language']}")
        print(f"   📄 Description: {repo['description'][:80]}...")
        print(f"   🔧 Open PRs: {repo['open_prs']}")
        
        print(f"   📋 Recent Pull Requests:")
        for pr in repo['prs']:
            print(f"      • PR #{pr['number']}: {pr['title'][:50]}...")
        
        print(f"   🚀 Test command: python main.py {repo['owner']} {repo['name']} {repo['prs'][0]['number']}")
        print("-" * 60)

def find_specific_language_repos(language="python"):
    """Find repositories for a specific programming language"""
    
    print(f"\n🔍 Finding {language.upper()} repositories with recent PRs...")
    
    try:
        # Search for recent repositories in the specified language
        r = requests.get(
            "https://api.github.com/search/repositories",
            params={
                "q": f"language:{language} stars:>100 pushed:>2024-08-01",
                "sort": "updated", 
                "order": "desc",
                "per_page": 10
            }
        )
        
        if r.status_code == 200:
            repos = r.json()["items"]
            active_repos = []
            
            for repo in repos:
                owner = repo["owner"]["login"]
                name = repo["name"]
                
                # Check for open pull requests
                pr_r = requests.get(f"https://api.github.com/repos/{owner}/{name}/pulls?state=open&per_page=3")
                
                if pr_r.status_code == 200:
                    prs = pr_r.json()
                    
                    if len(prs) > 0:
                        print(f"✅ {owner}/{name} - {len(prs)} open PRs")
                        for pr in prs:
                            print(f"   PR #{pr['number']}: {pr['title']}")
                        print(f"   Command: python main.py {owner} {name} {prs[0]['number']}")
                        print()
                        
                        active_repos.append({
                            "owner": owner,
                            "name": name,
                            "prs": prs
                        })
            
            return active_repos
        else:
            print(f"❌ Error: {r.status_code}")
            return []
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return []

def get_trending_repos():
    """Get trending repositories from GitHub"""
    
    print("\n🔥 Finding trending repositories...")
    
    # Some popular repos that usually have active PRs
    popular_repos = [
        {"owner": "microsoft", "name": "vscode"},
        {"owner": "tensorflow", "name": "tensorflow"},
        {"owner": "pytorch", "name": "pytorch"},
        {"owner": "django", "name": "django"},
        {"owner": "flask", "name": "flask"},
        {"owner": "requests", "name": "requests"},
        {"owner": "numpy", "name": "numpy"},
        {"owner": "pandas-dev", "name": "pandas"},
        {"owner": "scikit-learn", "name": "scikit-learn"},
        {"owner": "fastapi", "name": "fastapi"}
    ]
    
    active_repos = []
    
    for repo_info in popular_repos:
        owner = repo_info["owner"]
        name = repo_info["name"]
        
        try:
            # Check for open pull requests
            pr_r = requests.get(f"https://api.github.com/repos/{owner}/{name}/pulls?state=open&per_page=3")
            
            if pr_r.status_code == 200:
                prs = pr_r.json()
                
                if len(prs) > 0:
                    print(f"✅ {owner}/{name} - {len(prs)} open PRs")
                    for pr in prs:
                        print(f"   PR #{pr['number']}: {pr['title'][:60]}...")
                    print(f"   Command: python main.py {owner} {name} {prs[0]['number']}")
                    print()
                    
                    active_repos.append({
                        "owner": owner,
                        "name": name,
                        "prs": prs
                    })
            
        except Exception as e:
            print(f"❌ Error checking {owner}/{name}: {e}")
    
    return active_repos

if __name__ == "__main__":
    print("🤖 AI Code Reviewer - Repository Finder")
    print("Finding active repositories to test your system!")
    print("=" * 60)
    
    # Method 1: Find trending/popular repos
    print("\n📈 METHOD 1: Popular repositories with active PRs")
    trending = get_trending_repos()
    
    # Method 2: Search for Python repos
    print("\n🐍 METHOD 2: Recent Python repositories")
    python_repos = find_specific_language_repos("python")
    
    # Method 3: Search across languages
    print("\n🌍 METHOD 3: Multi-language search")
    general_repos = find_popular_repos_with_prs()
    
    print("\n" + "="*60)
    print("🎯 READY TO TEST!")
    print("Pick any repository from above and run:")
    print("python main.py <owner> <repo_name> <pr_number>")
    print("="*60)
