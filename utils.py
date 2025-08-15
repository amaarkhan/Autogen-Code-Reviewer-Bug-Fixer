"""
Utility functions for the AI Code Reviewer system
"""
import re
import os
from typing import List, Dict
from datetime import datetime

class CodeAnalyzer:
    """Utility class for analyzing code patterns and structures"""
    
    SECURITY_PATTERNS = {
        'weak_hash': [
            r'hashlib\.md5\(',
            r'hashlib\.sha1\(',
            r'\.digest\(\)',
        ],
        'sql_injection': [
            r'execute\(["\'].*%.*["\']',
            r'cursor\.execute\(.*\+.*\)',
            r'query.*=.*["\'].*%.*["\']',
        ],
        'hardcoded_secrets': [
            r'password\s*=\s*["\'][^"\']+["\']',
            r'api_key\s*=\s*["\'][^"\']+["\']',
            r'secret\s*=\s*["\'][^"\']+["\']',
        ],
        'unsafe_functions': [
            r'eval\(',
            r'exec\(',
            r'subprocess\.call\(',
            r'os\.system\(',
        ]
    }
    
    PERFORMANCE_PATTERNS = {
        'inefficient_loops': [
            r'for.*in.*range\(len\(',
            r'while.*len\(',
        ],
        'repeated_calculations': [
            r'for.*in.*:.*\.calculate\(',
            r'while.*:.*math\.',
        ],
        'memory_issues': [
            r'.*\[\].*for.*in.*range\(',
            r'.*\.append\(.*\).*for.*in.*',
        ]
    }
    
    @staticmethod
    def analyze_security_issues(code: str) -> List[Dict]:
        """Analyze code for security vulnerabilities"""
        issues = []
        lines = code.split('\n')
        
        for category, patterns in CodeAnalyzer.SECURITY_PATTERNS.items():
            for i, line in enumerate(lines, 1):
                for pattern in patterns:
                    if re.search(pattern, line, re.IGNORECASE):
                        issues.append({
                            'type': 'security',
                            'category': category,
                            'line': i,
                            'code': line.strip(),
                            'severity': 'high',
                            'description': f'Potential {category.replace("_", " ")} vulnerability'
                        })
        
        return issues
    
    @staticmethod
    def analyze_performance_issues(code: str) -> List[Dict]:
        """Analyze code for performance problems"""
        issues = []
        lines = code.split('\n')
        
        for category, patterns in CodeAnalyzer.PERFORMANCE_PATTERNS.items():
            for i, line in enumerate(lines, 1):
                for pattern in patterns:
                    if re.search(pattern, line):
                        issues.append({
                            'type': 'performance',
                            'category': category,
                            'line': i,
                            'code': line.strip(),
                            'severity': 'medium',
                            'description': f'Potential {category.replace("_", " ")} issue'
                        })
        
        return issues
    
    @staticmethod
    def get_code_complexity(code: str) -> Dict:
        """Calculate basic code complexity metrics"""
        lines = code.split('\n')
        
        metrics = {
            'total_lines': len(lines),
            'code_lines': len([l for l in lines if l.strip() and not l.strip().startswith('#')]),
            'comment_lines': len([l for l in lines if l.strip().startswith('#')]),
            'function_count': len(re.findall(r'def\s+\w+', code)),
            'class_count': len(re.findall(r'class\s+\w+', code)),
            'complexity_score': 0
        }
        
        # Simple complexity calculation
        complexity_indicators = [
            ('if', 1), ('elif', 1), ('else', 1),
            ('for', 2), ('while', 2),
            ('try', 1), ('except', 1),
            ('nested_function', 3)
        ]
        
        for indicator, weight in complexity_indicators:
            if indicator == 'nested_function':
                # Count nested functions (simplified)
                nested = len(re.findall(r'def\s+\w+.*:\s*\n.*def\s+\w+', code, re.MULTILINE))
                metrics['complexity_score'] += nested * weight
            else:
                count = len(re.findall(rf'\b{indicator}\b', code))
                metrics['complexity_score'] += count * weight
        
        return metrics

class ReviewFormatter:
    """Utility class for formatting review results"""
    
    @staticmethod
    def format_issue_summary(issues: List[Dict]) -> str:
        """Format issues into a readable summary"""
        if not issues:
            return "No issues found."
        
        severity_counts = {}
        for issue in issues:
            severity = issue.get('severity', 'unknown')
            severity_counts[severity] = severity_counts.get(severity, 0) + 1
        
        summary = f"Found {len(issues)} total issues:\n"
        for severity in ['critical', 'high', 'medium', 'low']:
            if severity in severity_counts:
                summary += f"  - {severity.title()}: {severity_counts[severity]}\n"
        
        return summary
    
    @staticmethod
    def format_github_comment(issue: Dict) -> str:
        """Format an issue for GitHub comment"""
        severity_emoji = {
            'critical': '🚨',
            'high': '⚠️',
            'medium': '⚡',
            'low': 'ℹ️'
        }
        
        emoji = severity_emoji.get(issue.get('severity', 'low'), 'ℹ️')
        
        comment = f"""{emoji} **{issue.get('category', 'Issue').replace('_', ' ').title()}**

**Severity:** {issue.get('severity', 'unknown').title()}
**Line:** {issue.get('line', 'N/A')}

**Description:** {issue.get('description', 'No description available')}

**Code:**
```python
{issue.get('code', '')}
```

**Recommendation:** {issue.get('fix_suggestion', 'See proposed fixes below')}
"""
        return comment

class FileManager:
    """Utility class for file operations"""
    
    @staticmethod
    def ensure_directory(path: str):
        """Ensure directory exists"""
        os.makedirs(path, exist_ok=True)
    
    @staticmethod
    def save_review_results(results: Dict, filename: str = None):
        """Save review results to JSON file"""
        import json
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"review_results/review_{timestamp}.json"
        
        FileManager.ensure_directory(os.path.dirname(filename))
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        return filename
    
    @staticmethod
    def load_review_results(filename: str) -> Dict:
        """Load review results from JSON file"""
        import json
        
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)

class ValidationUtils:
    """Utility functions for validation"""
    
    @staticmethod
    def is_supported_file(filename: str) -> bool:
        """Check if file is supported for review"""
        from config import REVIEW_CONFIG
        
        # Check extension
        if not any(filename.endswith(ext) for ext in REVIEW_CONFIG["supported_extensions"]):
            return False
        
        # Check ignore patterns
        if any(pattern in filename for pattern in REVIEW_CONFIG["ignore_patterns"]):
            return False
        
        return True
    
    @staticmethod
    def validate_github_credentials() -> bool:
        """Validate GitHub API credentials"""
        from config import GITHUB_TOKEN
        
        if not GITHUB_TOKEN or GITHUB_TOKEN == "your_github_token_here":
            return False
        
        try:
            from github_api import GitHubAPI
            github = GitHubAPI()
            # Try a simple API call to validate token
            # This would need actual implementation
            return True
        except:
            return False
    
    @staticmethod
    def validate_ai_credentials() -> bool:
        """Validate AI API credentials"""
        from config import GOOGLE_API_KEY
        
        if not GOOGLE_API_KEY or len(GOOGLE_API_KEY) < 20:
            return False
        
        return True
