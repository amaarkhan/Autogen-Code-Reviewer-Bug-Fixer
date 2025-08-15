#!/usr/bin/env python3
"""
Setup script for AI-Powered Code Reviewer & Bug Fixer
Run this to initialize the project and install dependencies
"""
import os
import sys
import subprocess
from pathlib import Path

def print_banner():
    """Print setup banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                🤖 AI Code Reviewer & Bug Fixer               ║
    ║                        Setup Script                         ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_dependencies():
    """Install required Python packages"""
    print("\n📦 Installing dependencies...")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def setup_environment():
    """Setup environment configuration"""
    print("\n🔧 Setting up environment...")
    
    env_file = Path(".env")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    # Create basic .env template
    env_template = """# AI Code Reviewer Configuration
# Get your Google AI API key from: https://aistudio.google.com/app/apikey
GOOGLE_API_KEY=your_google_api_key_here

# Get your GitHub token from: https://github.com/settings/tokens
# Required scopes: repo, read:org
GITHUB_TOKEN=your_github_token_here

# Whether to post comments to GitHub PRs
POST_COMMENTS=true

# Optional: OpenAI API key for alternative LLM
OPENAI_API_KEY=your_openai_api_key_here
"""
    
    try:
        with open(env_file, 'w') as f:
            f.write(env_template)
        print("✅ Created .env template file")
        print("   📝 Please edit .env with your API keys")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = [
        "review_results",
        "code_review_workspace",
        "logs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def verify_installation():
    """Verify the installation by running demo"""
    print("\n🧪 Verifying installation...")
    
    try:
        # Test imports
        import google.generativeai
        import requests
        import yaml
        print("✅ Core dependencies imported successfully")
        
        # Test demo
        print("🚀 Running demo to verify setup...")
        subprocess.check_call([sys.executable, "demo.py"])
        print("✅ Demo completed successfully")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except subprocess.CalledProcessError as e:
        print(f"❌ Demo failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Verification error: {e}")
        return False

def print_next_steps():
    """Print next steps for the user"""
    next_steps = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                        🎉 Setup Complete!                   ║
    ╚══════════════════════════════════════════════════════════════╝
    
    Next Steps:
    
    1. 🔑 Configure API Keys:
       Edit the .env file with your API keys:
       - Google AI API Key: https://aistudio.google.com/app/apikey
       - GitHub Token: https://github.com/settings/tokens
    
    2. 🧪 Test the System:
       python demo.py                    # Run demo with mock data
       python main.py owner repo pr_num  # Review real PR
    
    3. 🚀 Deploy (Optional):
       - Set up GitHub Actions workflow
       - Deploy to cloud platform
       - Integrate with your CI/CD pipeline
    
    4. 📚 Learn More:
       - Read README.md for detailed documentation
       - Check out the example outputs
       - Customize agents for your needs
    
    Happy code reviewing! 🤖✨
    """
    print(next_steps)

def main():
    """Main setup function"""
    print_banner()
    
    # Check prerequisites
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed during dependency installation")
        sys.exit(1)
    
    # Setup environment
    if not setup_environment():
        print("\n❌ Setup failed during environment configuration")
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Verify installation
    if not verify_installation():
        print("\n⚠️  Setup completed with warnings")
        print("   Please check the error messages above")
    
    # Print next steps
    print_next_steps()

if __name__ == "__main__":
    main()
