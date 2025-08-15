"""
Tests for the AI Code Reviewer system
"""
import unittest
from unittest.mock import Mock, patch
import json
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import CodeAnalyzer, ReviewFormatter, ValidationUtils
from github_api import GitHubAPI

class TestCodeAnalyzer(unittest.TestCase):
    """Test code analysis utilities"""
    
    def setUp(self):
        self.sample_code = """
import hashlib
import random

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def get_user(username):
    query = "SELECT * FROM users WHERE username = '%s'" % username
    return execute(query)

def generate_token():
    return ''.join(random.choice('abcdef') for _ in range(10))
"""
    
    def test_security_analysis(self):
        """Test security vulnerability detection"""
        issues = CodeAnalyzer.analyze_security_issues(self.sample_code)
        
        # Should find MD5 usage and SQL injection
        self.assertGreater(len(issues), 0)
        
        # Check for specific security issues
        security_types = [issue['category'] for issue in issues]
        self.assertIn('weak_hash', security_types)
        self.assertIn('sql_injection', security_types)
    
    def test_performance_analysis(self):
        """Test performance issue detection"""
        perf_code = """
for i in range(len(items)):
    process(items[i])

result = []
for item in range(1000000):
    result.append(expensive_calculation())
"""
        issues = CodeAnalyzer.analyze_performance_issues(perf_code)
        self.assertGreater(len(issues), 0)
    
    def test_complexity_calculation(self):
        """Test code complexity metrics"""
        metrics = CodeAnalyzer.get_code_complexity(self.sample_code)
        
        self.assertIn('total_lines', metrics)
        self.assertIn('code_lines', metrics)
        self.assertIn('function_count', metrics)
        self.assertGreater(metrics['function_count'], 0)

class TestReviewFormatter(unittest.TestCase):
    """Test review formatting utilities"""
    
    def setUp(self):
        self.sample_issues = [
            {
                'category': 'weak_hash',
                'severity': 'critical',
                'line': 5,
                'code': 'hashlib.md5(password.encode()).hexdigest()',
                'description': 'Using weak MD5 hashing'
            },
            {
                'category': 'sql_injection',
                'severity': 'high',
                'line': 8,
                'code': 'query = "SELECT * FROM users WHERE username = \'%s\'" % username',
                'description': 'Potential SQL injection vulnerability'
            }
        ]
    
    def test_issue_summary_formatting(self):
        """Test issue summary formatting"""
        summary = ReviewFormatter.format_issue_summary(self.sample_issues)
        
        self.assertIn('2 total issues', summary)
        self.assertIn('Critical: 1', summary)
        self.assertIn('High: 1', summary)
    
    def test_github_comment_formatting(self):
        """Test GitHub comment formatting"""
        comment = ReviewFormatter.format_github_comment(self.sample_issues[0])
        
        self.assertIn('🚨', comment)  # Critical severity emoji
        self.assertIn('**Weak Hash**', comment)
        self.assertIn('Line:** 5', comment)
        self.assertIn('```python', comment)

class TestValidationUtils(unittest.TestCase):
    """Test validation utilities"""
    
    def test_supported_file_detection(self):
        """Test file support detection"""
        # Mock config
        with patch('utils.REVIEW_CONFIG', {
            'supported_extensions': ['.py', '.js'],
            'ignore_patterns': ['node_modules/', '__pycache__/']
        }):
            self.assertTrue(ValidationUtils.is_supported_file('main.py'))
            self.assertTrue(ValidationUtils.is_supported_file('app.js'))
            self.assertFalse(ValidationUtils.is_supported_file('README.md'))
            self.assertFalse(ValidationUtils.is_supported_file('node_modules/lib.js'))

class TestGitHubAPI(unittest.TestCase):
    """Test GitHub API integration"""
    
    def setUp(self):
        self.api = GitHubAPI(token="fake_token")
    
    @patch('requests.get')
    def test_get_pull_request(self, mock_get):
        """Test pull request fetching"""
        # Mock response
        mock_response = Mock()
        mock_response.json.return_value = {
            'number': 123,
            'title': 'Test PR',
            'body': 'Test description'
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.api.get_pull_request('owner', 'repo', 123)
        
        self.assertEqual(result['number'], 123)
        self.assertEqual(result['title'], 'Test PR')
        mock_get.assert_called_once()
    
    @patch('requests.get')
    def test_get_pr_files(self, mock_get):
        """Test PR files fetching"""
        # Mock response
        mock_response = Mock()
        mock_response.json.return_value = [
            {'filename': 'main.py', 'status': 'modified', 'additions': 10}
        ]
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.api.get_pr_files('owner', 'repo', 123)
        
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['filename'], 'main.py')

class TestIntegration(unittest.TestCase):
    """Integration tests"""
    
    def test_demo_runs_successfully(self):
        """Test that demo script runs without errors"""
        try:
            from demo import run_demo
            # This should run without throwing exceptions
            result = run_demo()
            self.assertIsInstance(result, dict)
            self.assertIn('pr_summary', result)
        except ImportError:
            self.skipTest("Demo module not available")

if __name__ == '__main__':
    # Create test results directory
    os.makedirs('test_results', exist_ok=True)
    
    # Run tests with detailed output
    unittest.main(
        verbosity=2,
        buffer=True,
        exit=False
    )
