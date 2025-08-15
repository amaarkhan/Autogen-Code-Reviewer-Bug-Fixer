import requests
import json
import base64
import os
from github_api import GitHubAPI
from agents import CodeReviewAgents

def analyze_repository_files():
    """Analyze files in the repository directly since there are no PRs"""
    
    owner = "mahadrehmann"
    repo = "Autogen-Agents"
    
    # Initialize GitHub API
    github_api = GitHubAPI()
    
    print(f"Analyzing repository: {owner}/{repo}")
    print("=" * 50)
    
    # Get repository contents
    try:
        r = requests.get(f'https://api.github.com/repos/{owner}/{repo}/contents')
        if r.status_code != 200:
            print(f"Error fetching repository contents: {r.status_code}")
            return
            
        contents = r.json()
        
        # Filter for Python files
        python_files = [f for f in contents if f['name'].endswith('.py')]
        
        if not python_files:
            print("No Python files found in the repository")
            return
            
        print(f"Found {len(python_files)} Python files:")
        for f in python_files:
            print(f"- {f['name']}")
        
        print("\n" + "="*50)
        print("STARTING AI CODE REVIEW")
        print("="*50)
        
        # Initialize review agents
        agents = CodeReviewAgents()
        
        # Analyze each Python file
        for file_info in python_files:
            filename = file_info['name']
            print(f"\n🔍 Analyzing: {filename}")
            print("-" * 30)
            
            # Get file content
            file_r = requests.get(file_info['download_url'])
            if file_r.status_code == 200:
                file_content = file_r.text
                
                # Create mock PR data and file data for review
                mock_pr_data = {
                    'title': f"Code review for {filename}",
                    'body': f"AI-powered code review analysis of {filename}",
                    'user': {'login': 'ai-reviewer'},
                    'number': 1
                }
                
                mock_files_data = [{
                    'filename': filename,
                    'status': 'modified',
                    'additions': len(file_content.split('\n')),
                    'deletions': 0,
                    'changes': len(file_content.split('\n')),
                    'patch': file_content,
                    'raw_url': file_info['download_url']
                }]
                
                try:
                    # Run AI code review
                    review_result = agents.review_code(mock_pr_data, mock_files_data)
                    
                    print(f"\n📊 REVIEW RESULTS FOR {filename}")
                    print("="*40)
                    print(review_result)
                    print("\n" + "="*40)
                    
                except Exception as e:
                    print(f"Error reviewing {filename}: {e}")
            else:
                print(f"Could not fetch content for {filename}")
    
    except Exception as e:
        print(f"Error analyzing repository: {e}")

if __name__ == "__main__":
    analyze_repository_files()
