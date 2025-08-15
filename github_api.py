"""
GitHub API integration for fetching pull request data
"""
import requests
import json
from typing import Dict, List, Optional
from config import GITHUB_TOKEN, GITHUB_BASE_URL

class GitHubAPI:
    def __init__(self, token: str = None):
        self.token = token or GITHUB_TOKEN
        self.headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json",
            "Content-Type": "application/json"
        }
    
    def get_pull_request(self, owner: str, repo: str, pr_number: int) -> Dict:
        """Fetch pull request details"""
        url = f"{GITHUB_BASE_URL}/repos/{owner}/{repo}/pulls/{pr_number}"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def get_pr_files(self, owner: str, repo: str, pr_number: int) -> List[Dict]:
        """Fetch files changed in the pull request"""
        url = f"{GITHUB_BASE_URL}/repos/{owner}/{repo}/pulls/{pr_number}/files"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def get_file_content(self, owner: str, repo: str, path: str, ref: str = None) -> str:
        """Fetch file content from repository"""
        url = f"{GITHUB_BASE_URL}/repos/{owner}/{repo}/contents/{path}"
        if ref:
            url += f"?ref={ref}"
        
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        
        file_data = response.json()
        if file_data.get('encoding') == 'base64':
            import base64
            return base64.b64decode(file_data['content']).decode('utf-8')
        return file_data['content']
    
    def create_review_comment(self, owner: str, repo: str, pr_number: int, 
                            commit_id: str, path: str, line: int, body: str) -> Dict:
        """Create a review comment on a specific line"""
        url = f"{GITHUB_BASE_URL}/repos/{owner}/{repo}/pulls/{pr_number}/comments"
        data = {
            "body": body,
            "commit_id": commit_id,
            "path": path,
            "line": line
        }
        response = requests.post(url, headers=self.headers, json=data)
        response.raise_for_status()
        return response.json()
    
    def create_pr_review(self, owner: str, repo: str, pr_number: int, 
                        commit_id: str, body: str, event: str = "COMMENT", 
                        comments: List[Dict] = None) -> Dict:
        """Create a pull request review"""
        url = f"{GITHUB_BASE_URL}/repos/{owner}/{repo}/pulls/{pr_number}/reviews"
        data = {
            "commit_id": commit_id,
            "body": body,
            "event": event  # APPROVE, REQUEST_CHANGES, or COMMENT
        }
        if comments:
            data["comments"] = comments
        
        response = requests.post(url, headers=self.headers, json=data)
        response.raise_for_status()
        return response.json()
    
    def create_branch(self, owner: str, repo: str, branch_name: str, base_sha: str) -> Dict:
        """Create a new branch"""
        url = f"{GITHUB_BASE_URL}/repos/{owner}/{repo}/git/refs"
        data = {
            "ref": f"refs/heads/{branch_name}",
            "sha": base_sha
        }
        response = requests.post(url, headers=self.headers, json=data)
        response.raise_for_status()
        return response.json()
    
    def update_file(self, owner: str, repo: str, path: str, content: str, 
                   message: str, branch: str, sha: str = None) -> Dict:
        """Update file content in repository"""
        url = f"{GITHUB_BASE_URL}/repos/{owner}/{repo}/contents/{path}"
        
        import base64
        encoded_content = base64.b64encode(content.encode('utf-8')).decode('utf-8')
        
        data = {
            "message": message,
            "content": encoded_content,
            "branch": branch
        }
        
        if sha:
            data["sha"] = sha
        
        response = requests.put(url, headers=self.headers, json=data)
        response.raise_for_status()
        return response.json()
    
    def create_pull_request(self, owner: str, repo: str, title: str, body: str, 
                          head: str, base: str) -> Dict:
        """Create a new pull request"""
        url = f"{GITHUB_BASE_URL}/repos/{owner}/{repo}/pulls"
        data = {
            "title": title,
            "body": body,
            "head": head,
            "base": base
        }
        response = requests.post(url, headers=self.headers, json=data)
        response.raise_for_status()
        return response.json()
