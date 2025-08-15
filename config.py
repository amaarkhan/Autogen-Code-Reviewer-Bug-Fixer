"""
Configuration settings for the AI-Powered Code Reviewer & Bug Fixer
"""
import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")  # You'll need to add this to .env

# GitHub Configuration
GITHUB_BASE_URL = "https://api.github.com"

# Agent Configuration
AGENT_CONFIG = {
    "model": "gemini-1.5-flash",
    "temperature": 0.1,
    "max_tokens": 4000,
}

# Code Review Configuration
REVIEW_CONFIG = {
    "max_files_per_review": 20,
    "supported_extensions": [
        # Python
        ".py", ".pyx", ".pyi", ".pyw",
        # JavaScript/TypeScript
        ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs",
        # Web Technologies
        ".html", ".htm", ".css", ".scss", ".sass", ".less",
        ".vue", ".svelte", ".php", ".asp", ".aspx",
        # Java/JVM Languages
        ".java", ".kt", ".kts", ".scala", ".clj", ".cljs", ".groovy",
        # C/C++
        ".c", ".cpp", ".cc", ".cxx", ".c++", ".h", ".hpp", ".hh", ".hxx",
        # C#/.NET
        ".cs", ".vb", ".fs", ".fsx",
        # Go
        ".go",
        # Rust
        ".rs",
        # Ruby
        ".rb", ".rbw", ".rake", ".gemspec",
        # Swift
        ".swift",
        # Objective-C
        ".m", ".mm",
        # Dart
        ".dart",
        # Kotlin
        ".kt", ".kts",
        # Shell/Bash
        ".sh", ".bash", ".zsh", ".fish", ".ps1", ".bat", ".cmd",
        # SQL
        ".sql", ".mysql", ".postgresql", ".sqlite",
        # R
        ".r", ".R", ".rmd", ".rnw",
        # MATLAB
        ".m", ".mlx",
        # Perl
        ".pl", ".pm", ".perl",
        # Lua
        ".lua",
        # Haskell
        ".hs", ".lhs",
        # Erlang/Elixir
        ".erl", ".ex", ".exs",
        # Lisp
        ".lisp", ".lsp", ".cl",
        # Scheme
        ".scm", ".ss",
        # Assembly
        ".asm", ".s",
        # Configuration Files
        ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".conf",
        ".xml", ".plist", ".properties",
        # Dockerfile
        ".dockerfile", "Dockerfile", "Containerfile",
        # Terraform
        ".tf", ".tfvars",
        # Ansible
        ".ansible",
        # Jupyter Notebooks
        ".ipynb",
        # Markdown & Documentation
        ".md", ".markdown", ".rst", ".txt", ".adoc",
        # LaTeX
        ".tex", ".sty", ".cls",
        # Makefile
        "Makefile", "makefile", ".mk",
        # CMake
        ".cmake", "CMakeLists.txt",
        # Protocol Buffers
        ".proto",
        # GraphQL
        ".graphql", ".gql",
        # WASM
        ".wat", ".wast"
    ],
    "ignore_patterns": [
        "node_modules/", "__pycache__/", ".git/", "dist/", "build/", 
        "target/", "bin/", "obj/", ".venv/", "venv/", "env/",
        ".idea/", ".vscode/", "*.min.js", "*.min.css",
        "package-lock.json", "yarn.lock", "Pipfile.lock",
        ".DS_Store", "thumbs.db", "*.pyc", "*.pyo",
        "coverage/", ".coverage", ".nyc_output/"
    ],
}

# Fix Configuration
FIX_CONFIG = {
    "auto_fix_enabled": True,
    "create_pr_for_fixes": True,
    "fix_branch_prefix": "ai-fix/",
}
