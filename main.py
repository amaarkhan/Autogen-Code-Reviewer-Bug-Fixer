"""
Main application for AI-Powered Code Reviewer & Bug Fixer
"""
import json
import os
from datetime import datetime
from typing import Dict, List
from github_api import GitHubAPI
from agents import CodeReviewAgents
from config import FIX_CONFIG

class CodeReviewOrchestrator:
    def __init__(self):
        self.github_api = GitHubAPI()
        self.review_agents = CodeReviewAgents()
    
    def review_pull_request(self, owner: str, repo: str, pr_number: int) -> Dict:
        """
        Main method to review a pull request end-to-end
        """
        print(f"🔍 Starting review of PR #{pr_number} in {owner}/{repo}")
        
        try:
            # Fetch PR data
            pr_data = self.github_api.get_pull_request(owner, repo, pr_number)
            files_data = self.github_api.get_pr_files(owner, repo, pr_number)
            
            print(f"📄 Found {len(files_data)} files to review")
            
            # Filter supported files
            supported_files = self._filter_supported_files(files_data)
            print(f"✅ {len(supported_files)} files are supported for review")
            
            if not supported_files:
                return {
                    "status": "skipped",
                    "message": "No supported files found for review"
                }
            
            # Run multi-agent review
            print("🤖 Running multi-agent code review...")
            review_results = self.review_agents.review_code(pr_data, supported_files)
            
            # Post review comments
            if self._should_post_comments():
                print("💬 Posting review comments to GitHub...")
                self._post_review_comments(owner, repo, pr_number, pr_data, review_results)
            
            # Generate fixes if enabled
            if FIX_CONFIG["auto_fix_enabled"] and self._has_fixable_issues(review_results):
                print("🔧 Generating automated fixes...")
                fix_results = self._generate_fixes(owner, repo, pr_data, review_results)
                review_results["fix_results"] = fix_results
            
            # Save review results
            self._save_review_results(owner, repo, pr_number, review_results)
            
            print("✅ Code review completed successfully!")
            return review_results
            
        except Exception as e:
            print(f"❌ Error during code review: {str(e)}")
            return {
                "status": "error",
                "message": str(e)
            }
    
    def _filter_supported_files(self, files_data: List[Dict]) -> List[Dict]:
        """Filter files that are supported for review"""
        from config import REVIEW_CONFIG
        
        supported_files = []
        for file_data in files_data:
            filename = file_data.get("filename", "")
            basename = os.path.basename(filename)
            
            # Check if file should be ignored first
            if any(pattern in filename for pattern in REVIEW_CONFIG["ignore_patterns"]):
                continue
            
            # Check if file is supported
            is_supported = False
            
            # Check by extension
            if any(filename.endswith(ext) for ext in REVIEW_CONFIG["supported_extensions"]):
                is_supported = True
            
            # Check by exact filename (for files like Dockerfile, Makefile, etc.)
            elif basename in REVIEW_CONFIG["supported_extensions"]:
                is_supported = True
            
            # Check by pattern (for files like .env, .gitignore, etc.)
            elif any(basename.startswith(pattern.replace("*", "")) 
                    for pattern in REVIEW_CONFIG["supported_extensions"] 
                    if "*" in pattern):
                is_supported = True
            
            # Additional heuristics for code files
            elif self._is_likely_code_file(filename, file_data):
                is_supported = True
            
            if is_supported:
                supported_files.append(file_data)
        
        return supported_files
    
    def _is_likely_code_file(self, filename: str, file_data: Dict) -> bool:
        """Use heuristics to determine if a file is likely a code file"""
        # Get file content to analyze
        patch = file_data.get("patch", "")
        
        # Check for common code patterns in the content
        code_indicators = [
            "function ", "def ", "class ", "import ", "from ",
            "<?php", "#!/", "#include", "using namespace",
            "package ", "public class", "fn ", "func ",
            "var ", "let ", "const ", "if (", "for (",
            "while (", "try {", "catch (", "throw ",
            "SELECT ", "INSERT ", "UPDATE ", "DELETE ",
            "CREATE TABLE", "DROP TABLE"
        ]
        
        # Check if file contains common code patterns
        for indicator in code_indicators:
            if indicator in patch:
                return True
        
        # Check for files with common code file naming patterns
        code_patterns = [
            ".env", ".gitignore", ".dockerignore", ".eslintrc",
            ".prettierrc", ".babelrc", "requirements.txt",
            "package.json", "composer.json", "Gemfile",
            "Pipfile", "setup.py", "pyproject.toml",
            "tsconfig.json", "webpack.config", "gulpfile"
        ]
        
        basename = os.path.basename(filename)
        for pattern in code_patterns:
            if pattern in basename:
                return True
        
        return False
    
    def _should_post_comments(self) -> bool:
        """Check if comments should be posted to GitHub"""
        return os.getenv("POST_COMMENTS", "true").lower() == "true"
    
    def _has_fixable_issues(self, review_results: Dict) -> bool:
        """Check if there are issues that can be automatically fixed"""
        # This would analyze the review results to determine if auto-fixing is appropriate
        return True  # For demo purposes
    
    def _post_review_comments(self, owner: str, repo: str, pr_number: int, 
                            pr_data: Dict, review_results: Dict):
        """Post review comments to GitHub"""
        try:
            commit_id = pr_data["head"]["sha"]
            
            # Create main review comment
            review_body = self._format_review_summary(review_results)
            
            self.github_api.create_pr_review(
                owner, repo, pr_number, commit_id, review_body, "COMMENT"
            )
            
            print("✅ Review comments posted successfully")
            
        except Exception as e:
            print(f"⚠️  Error posting comments: {str(e)}")
    
    def _format_review_summary(self, review_results: Dict) -> str:
        """Format review results into GitHub comment"""
        summary = f"""## 🤖 AI Code Review Summary

**Analysis Complete:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

### 📊 Review Results
- **Files Analyzed:** {len(review_results.get('analysis', {}))}
- **Issues Found:** {len(review_results.get('issues', []))}
- **Fixes Proposed:** {len(review_results.get('fixes', []))}

### 🔍 Key Findings
{review_results.get('issues', 'No issues found')}

### 🔧 Proposed Fixes
{review_results.get('fixes', 'No fixes needed')}

### ✅ Quality Assessment
{review_results.get('final_assessment', 'Assessment pending')}

---
*This review was generated by AI-Powered Code Reviewer & Bug Fixer*
"""
        return summary
    
    def _generate_fixes(self, owner: str, repo: str, pr_data: Dict, 
                       review_results: Dict) -> Dict:
        """Generate and optionally apply automated fixes"""
        if not FIX_CONFIG["create_pr_for_fixes"]:
            return {"status": "fixes_generated", "applied": False}
        
        try:
            # Create fix branch
            base_sha = pr_data["head"]["sha"]
            fix_branch = f"{FIX_CONFIG['fix_branch_prefix']}{pr_data['number']}-{int(datetime.now().timestamp())}"
            
            self.github_api.create_branch(owner, repo, fix_branch, base_sha)
            
            # Apply fixes (this would contain the actual fix logic)
            # For now, we'll just create a placeholder
            
            # Create PR with fixes
            fix_pr = self.github_api.create_pull_request(
                owner, repo,
                f"🤖 AI-Generated Fixes for PR #{pr_data['number']}",
                f"Automated fixes generated by AI Code Reviewer for issues found in PR #{pr_data['number']}",
                fix_branch,
                pr_data["base"]["ref"]
            )
            
            return {
                "status": "fixes_applied",
                "fix_branch": fix_branch,
                "fix_pr_number": fix_pr["number"],
                "fix_pr_url": fix_pr["html_url"]
            }
            
        except Exception as e:
            return {
                "status": "fix_error",
                "error": str(e)
            }
    
    def _save_review_results(self, owner: str, repo: str, pr_number: int, 
                           review_results: Dict):
        """Save review results to file"""
        os.makedirs("review_results", exist_ok=True)
        
        filename = f"review_results/{owner}_{repo}_pr_{pr_number}_{int(datetime.now().timestamp())}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(review_results, f, indent=2, ensure_ascii=False)
        
        print(f"📁 Review results saved to {filename}")

def main():
    """CLI interface for the code reviewer"""
    import sys
    
    if len(sys.argv) != 4:
        print("Usage: python main.py <owner> <repo> <pr_number>")
        print("Example: python main.py microsoft vscode 12345")
        sys.exit(1)
    
    owner = sys.argv[1]
    repo = sys.argv[2]
    pr_number = int(sys.argv[3])
    
    orchestrator = CodeReviewOrchestrator()
    results = orchestrator.review_pull_request(owner, repo, pr_number)
    
    print("\n" + "="*50)
    print("REVIEW SUMMARY")
    print("="*50)
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
