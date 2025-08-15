# 🤖 AI-Powered Code Reviewer & Bug Fixer

An intelligent multi-agent system that automatically reviews pull requests, identifies bugs and issues, and generates corrected code with detailed explanations. This project demonstrates advanced LLM integration with DevOps workflows and showcases real developer automation.

## 🌟 Features

### Core Capabilities
- **📖 Developer Agent**: Reads and analyzes PR code changes with deep understanding
- **🔍 Code Reviewer Agent**: Finds potential bugs, performance issues, and style violations  
- **🔧 Bug Fixer Agent**: Generates corrected code with detailed explanations
- **✅ QA Agent**: Validates fixes and ensures quality standards
- **🔄 GitHub Integration**: Direct integration with GitHub API for seamless workflow

### What It Detects
- **Security vulnerabilities** (weak hashing, injection risks, etc.)
- **Performance bottlenecks** and inefficient code patterns
- **Logic errors** and potential runtime issues
- **Code style violations** and maintainability issues
- **Missing error handling** and edge cases
- **Architecture and design problems**

### Automation Features
- **Automated PR Reviews**: Posts detailed review comments on GitHub
- **Fix Generation**: Creates pull requests with corrected code
- **Multi-language Support**: Python, JavaScript, TypeScript, Java, C++, Go, Rust
- **Structured Output**: JSON reports with severity levels and recommendations

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Google Generative AI API key
- GitHub Personal Access Token

### Installation

1. **Clone and setup**:
```bash
git clone <your-repo>
cd Autogen-Code-reviewer&Fixer
pip install -r requirements.txt
```

2. **Configure environment**:
```bash
# Create .env file with your API keys
GOOGLE_API_KEY=your_google_api_key_here
GITHUB_TOKEN=your_github_token_here
POST_COMMENTS=true
```

3. **Run demo** (no API keys required):
```bash
python demo.py
```

4. **Review real PR**:
```bash
python main.py microsoft vscode 12345
```

## 📁 Project Structure

```
├── main.py              # Main orchestrator application
├── agents.py            # Multi-agent system using AutoGen
├── github_api.py        # GitHub API integration
├── config.py            # Configuration settings
├── demo.py              # Demo with mock data
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables
└── review_results/      # Generated review reports
```

## 🔧 Configuration

### Agent Settings (`config.py`)
```python
AGENT_CONFIG = {
    "model": "gemini-1.5-pro",
    "temperature": 0.1,
    "max_tokens": 4000,
}
```

### Review Configuration
```python
REVIEW_CONFIG = {
    "max_files_per_review": 10,
    "supported_extensions": [".py", ".js", ".ts", ".java", ".cpp"],
    "ignore_patterns": ["node_modules/", "__pycache__/", ".git/"],
}
```

## 🤖 Agent Architecture

### 1. Developer Agent
- **Role**: Code analysis and understanding
- **Tasks**: Extract components, identify purpose, flag complex sections
- **Output**: Structured code summary and analysis

### 2. Code Reviewer Agent  
- **Role**: Bug detection and quality assessment
- **Tasks**: Find security issues, performance problems, style violations
- **Output**: Categorized issues with severity levels

### 3. Bug Fixer Agent
- **Role**: Solution generation
- **Tasks**: Create corrected code, maintain style consistency
- **Output**: Fixed code with explanations

### 4. QA Agent
- **Role**: Validation and quality assurance
- **Tasks**: Verify fixes, ensure no new issues introduced
- **Output**: Final approval and testing recommendations

## 📊 Example Output

```json
{
  "pr_summary": "Add user authentication system",
  "analysis": "Added JWT-based auth with password hashing...",
  "issues": [
    {
      "severity": "Critical",
      "file": "auth/authentication.py",
      "line": 10,
      "issue": "Using MD5 for password hashing",
      "explanation": "MD5 is cryptographically broken..."
    }
  ],
  "fixes": [
    {
      "file": "auth/authentication.py", 
      "original": "hashlib.md5(password.encode()).hexdigest()",
      "fixed": "bcrypt.hashpw(password.encode('utf-8'), salt)",
      "explanation": "Replaced MD5 with bcrypt for secure hashing"
    }
  ],
  "final_assessment": "Approved with critical security fixes applied"
}
```

## 🔗 GitHub Integration

### Automated Comments
The system automatically posts review comments to GitHub PRs:
- **Main review summary** with overall assessment
- **Line-specific comments** for individual issues
- **Fix suggestions** with code examples
- **Testing recommendations**

### Fix Pull Requests
When enabled, creates new PRs with automated fixes:
- **Fix branch**: `ai-fix/pr-123-timestamp`
- **Detailed description** of all changes made
- **References** to original issues

## 🛠️ Usage Examples

### Review a Public Repository PR
```bash
python main.py facebook react 25678
```

### Review with Custom Settings
```python
from main import CodeReviewOrchestrator

orchestrator = CodeReviewOrchestrator()
results = orchestrator.review_pull_request("owner", "repo", 123)
```

### Programmatic Integration
```python
from github_api import GitHubAPI
from agents import CodeReviewAgents

# Custom workflow
github = GitHubAPI(token="your_token")
agents = CodeReviewAgents()

pr_data = github.get_pull_request("owner", "repo", 123)
files = github.get_pr_files("owner", "repo", 123)
review = agents.review_code(pr_data, files)
```

## 🎯 Why This Project Stands Out

### For Your Resume
- **✅ LLM Integration**: Advanced use of large language models in production
- **✅ DevOps Automation**: Real developer workflow optimization  
- **✅ Multi-Agent Systems**: Sophisticated AI agent coordination
- **✅ API Integration**: GitHub API, Google AI, webhook handling
- **✅ Software Engineering**: Clean architecture, error handling, testing

### Technical Skills Demonstrated
- **Python Development**: Advanced OOP, async programming, API design
- **AI/ML Integration**: LLM prompting, multi-agent orchestration
- **DevOps Tools**: GitHub Actions, CI/CD integration, automation
- **Software Architecture**: Modular design, separation of concerns
- **Quality Assurance**: Automated testing, code quality metrics

## 🚀 Deployment Options

### Local Development
```bash
python demo.py  # Run demo locally
```

### Docker Deployment
```dockerfile
FROM python:3.9
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
```

### GitHub Actions Integration
```yaml
name: AI Code Review
on: [pull_request]
jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run AI Review
        run: python main.py ${{ github.repository_owner }} ${{ github.event.repository.name }} ${{ github.event.number }}
```

## 🔮 Future Enhancements

- **🧪 Test Generation**: Automatically generate unit tests for fixes
- **📈 Metrics Dashboard**: Track code quality improvements over time  
- **🔌 IDE Integration**: VS Code extension for real-time reviews
- **🌐 Web Interface**: Browser-based review dashboard
- **📱 Slack/Teams**: Integration with team communication tools
- **🤖 Custom Agents**: Domain-specific reviewers (security, performance, etc.)

## 📝 License

MIT License - feel free to use this for your own projects and portfolio!

## 🤝 Contributing

This is a portfolio project, but contributions and suggestions are welcome! Feel free to:
- Report bugs or issues
- Suggest new features  
- Submit pull requests
- Share your own implementations

---

**Built with ❤️ to showcase AI-powered developer tools and modern software engineering practices.**
