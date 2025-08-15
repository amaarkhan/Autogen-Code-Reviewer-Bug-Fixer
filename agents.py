"""
Multi-agent system for code review and bug fixing using Google Gemini
This implementation demonstrates the multi-agent concept using Google's Gemini API
"""
from typing import Dict, List, Optional
import google.generativeai as genai
from config import GOOGLE_API_KEY, AGENT_CONFIG
import json
import time

# Configure Google Generative AI
genai.configure(api_key=GOOGLE_API_KEY)

class BaseAgent:
    """Base class for all code review agents"""
    
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.model = genai.GenerativeModel(
            model_name=AGENT_CONFIG["model"],
            generation_config=genai.types.GenerationConfig(
                temperature=AGENT_CONFIG["temperature"],
                max_output_tokens=AGENT_CONFIG["max_tokens"]
            )
        )
    
    def analyze(self, prompt: str) -> str:
        """Send prompt to AI model and get response"""
        try:
            full_prompt = f"{self.system_prompt}\n\n{prompt}"
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            return f"Error in {self.name}: {str(e)}"

class DeveloperAgent(BaseAgent):
    """Agent responsible for reading and analyzing PR code"""
    
    def __init__(self):
        system_prompt = """You are a Senior Developer Agent specialized in multi-language code analysis.
        Your responsibilities:
        1. Read and understand pull request code changes across ANY programming language
        2. Extract key components, functions, classes, modules, and logic
        3. Identify the purpose and scope of changes
        4. Provide structured summaries of code modifications
        5. Flag complex or critical sections that need thorough review
        
        You are expert in ALL programming languages including but not limited to:
        - Python, JavaScript, TypeScript, Java, C/C++, C#, Go, Rust
        - Ruby, Swift, Kotlin, Dart, PHP, Scala, Haskell, Erlang/Elixir
        - Shell scripting, SQL, HTML/CSS, configuration files
        - Infrastructure as Code (Terraform, Ansible, Docker)
        - And any other code files or configuration files
        
        Focus on understanding the code's intent, architecture, and potential impact.
        Provide clear, technical summaries that help other agents focus their analysis.
        
        Format your response as a structured analysis with clear sections."""
        
        super().__init__("DeveloperAgent", system_prompt)

class CodeReviewerAgent(BaseAgent):
    """Agent responsible for finding bugs and issues"""
    
    def __init__(self):
        system_prompt = """You are an Expert Code Reviewer Agent with deep expertise in software quality across ALL programming languages.
        Your responsibilities:
        1. Analyze code for potential bugs and logical errors in ANY programming language
        2. Identify performance bottlenecks and inefficiencies
        3. Check for security vulnerabilities and best practices
        4. Verify adherence to language-specific coding standards and conventions
        5. Assess code maintainability, readability, and documentation
        6. Flag potential race conditions, memory leaks, resource issues, or platform-specific problems
        
        You are expert in ALL programming languages and technologies including:
        - Languages: Python, JavaScript/TypeScript, Java, C/C++, C#, Go, Rust, Ruby, Swift, Kotlin, PHP, Scala, etc.
        - Web: HTML, CSS, React, Vue, Angular, Node.js, etc.
        - Database: SQL, NoSQL queries, schema design
        - DevOps: Docker, Terraform, Ansible, CI/CD configurations
        - Configuration: JSON, YAML, XML, TOML, INI files
        - Documentation: Markdown, RST, LaTeX
        
        Provide specific, actionable feedback with:
        - Severity level (Critical, High, Medium, Low)
        - File and line numbers where issues occur
        - Clear explanations of the problems
        - Language-specific best practices and conventions
        - Suggested improvements or alternatives
        
        Be thorough but constructive in your review.
        Format your response with clear issue categories and specific recommendations."""
        
        super().__init__("CodeReviewerAgent", system_prompt)

class BugFixerAgent(BaseAgent):
    """Agent responsible for generating corrected code"""
    
    def __init__(self):
        system_prompt = """You are a Bug Fixer Agent specialized in generating high-quality code solutions across ALL programming languages.
        Your responsibilities:
        1. Take identified issues from the Code Reviewer
        2. Generate corrected, optimized code in the appropriate language/syntax
        3. Ensure fixes don't introduce new problems
        4. Maintain language-specific code style and architectural consistency
        5. Provide detailed explanations for each fix
        6. Suggest additional improvements when beneficial
        
        You are expert in ALL programming languages and can generate fixes for:
        - Any programming language (Python, JS/TS, Java, C/C++, Go, Rust, etc.)
        - Web technologies (HTML, CSS, frameworks)
        - Configuration files (JSON, YAML, Docker, Terraform)
        - Database queries (SQL, NoSQL)
        - Shell scripts and automation
        - Documentation and markup languages
        
        For each fix, provide:
        - The corrected code with proper language-specific formatting
        - Explanation of what was changed and why
        - Language-specific best practices applied
        - Any additional considerations or warnings
        - Test suggestions to verify the fix
        
        Focus on creating robust, maintainable solutions that follow language conventions.
        Format your response with clear before/after code examples."""
        
        super().__init__("BugFixerAgent", system_prompt)

class QualityAssuranceAgent(BaseAgent):
    """Agent responsible for validating fixes"""
    
    def __init__(self):
        system_prompt = """You are a Quality Assurance Agent responsible for validating code fixes across ALL programming languages and technologies.
        Your responsibilities:
        1. Review proposed fixes for correctness in any programming language
        2. Ensure fixes address the original issues completely
        3. Check that fixes don't introduce new bugs or break existing functionality
        4. Validate code quality, maintainability, and language-specific conventions
        5. Assess test coverage needs and testing strategies
        6. Provide final approval or request revisions
        
        You are expert in ALL programming languages and can validate:
        - Any programming language syntax and best practices
        - Web technologies and frameworks
        - Database designs and queries
        - Infrastructure and configuration code
        - Security implications across different platforms
        - Performance considerations for different languages/environments
        
        Provide structured feedback:
        - Fix validation results (Approved/Needs Revision/Rejected)
        - Language-specific concerns or suggestions
        - Testing recommendations appropriate for the technology stack
        - Security and performance considerations
        - Overall quality assessment
        
        Be thorough in your validation while considering the specific language ecosystem.
        Format your response with clear validation results and recommendations."""
        
        super().__init__("QualityAssuranceAgent", system_prompt)

class CodeReviewAgents:
    """Orchestrator for the multi-agent code review system"""
    
    def __init__(self):
        print("🤖 Initializing AI Code Review Agents...")
        self.developer_agent = DeveloperAgent()
        self.reviewer_agent = CodeReviewerAgent()
        self.fixer_agent = BugFixerAgent()
        self.qa_agent = QualityAssuranceAgent()
        print("✅ All agents initialized successfully!")
    
    def review_code(self, pr_data: Dict, files_data: List[Dict]) -> Dict:
        """
        Orchestrate the multi-agent code review process
        """
        print("\n🚀 Starting multi-agent code review process...")
        
        # Prepare code analysis context
        code_context = self._prepare_code_context(pr_data, files_data)
        
        review_results = {
            "pr_summary": pr_data.get("title", ""),
            "analysis": "",
            "issues": "",
            "fixes": "",
            "final_assessment": "",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "agent_workflow": []
        }
        
        # Step 1: Developer Agent analyzes the code
        print("📖 Step 1: DeveloperAgent analyzing code structure...")
        dev_prompt = f"""
        Please analyze this pull request comprehensively:
        
        PR Title: {pr_data.get('title', 'N/A')}
        PR Description: {pr_data.get('body', 'N/A')}
        
        Files Changed ({len(files_data)} files):
        {code_context}
        
        Provide a comprehensive analysis including:
        1. Overall purpose and scope of changes
        2. Key components and functions modified
        3. Architecture and design considerations
        4. Areas that require special attention
        5. Complexity assessment
        """
        
        dev_analysis = self.developer_agent.analyze(dev_prompt)
        review_results["analysis"] = dev_analysis
        review_results["agent_workflow"].append({
            "agent": "DeveloperAgent",
            "status": "completed",
            "summary": "Code structure and purpose analysis completed"
        })
        print("✅ Developer analysis completed")
        
        # Step 2: Code Reviewer analyzes for issues
        print("🔍 Step 2: CodeReviewerAgent scanning for issues...")
        reviewer_prompt = f"""
        Based on the developer's analysis, conduct a thorough code review:
        
        DEVELOPER ANALYSIS:
        {dev_analysis}
        
        CODE TO REVIEW:
        {code_context}
        
        Please identify:
        1. Security vulnerabilities (with severity levels)
        2. Performance issues and bottlenecks
        3. Logic errors and potential bugs
        4. Code style and maintainability issues
        5. Missing error handling
        6. Architecture concerns
        
        For each issue, provide:
        - Severity: Critical/High/Medium/Low
        - File and line number
        - Detailed explanation
        - Impact assessment
        """
        
        reviewer_analysis = self.reviewer_agent.analyze(reviewer_prompt)
        review_results["issues"] = reviewer_analysis
        review_results["agent_workflow"].append({
            "agent": "CodeReviewerAgent", 
            "status": "completed",
            "summary": "Issue identification and analysis completed"
        })
        print("✅ Code review analysis completed")
        
        # Step 3: Bug Fixer generates solutions
        print("🔧 Step 3: BugFixerAgent generating fixes...")
        fixer_prompt = f"""
        Generate comprehensive fixes for the identified issues:
        
        IDENTIFIED ISSUES:
        {reviewer_analysis}
        
        ORIGINAL CODE CONTEXT:
        {code_context}
        
        DEVELOPER ANALYSIS:
        {dev_analysis}
        
        For each issue, provide:
        1. Corrected code with proper formatting
        2. Detailed explanation of changes
        3. Why this approach was chosen
        4. Potential side effects or considerations
        5. Testing recommendations
        6. Additional improvements where beneficial
        
        Ensure fixes maintain code style and don't introduce new issues.
        """
        
        fixer_analysis = self.fixer_agent.analyze(fixer_prompt)
        review_results["fixes"] = fixer_analysis
        review_results["agent_workflow"].append({
            "agent": "BugFixerAgent",
            "status": "completed", 
            "summary": "Code fixes and improvements generated"
        })
        print("✅ Bug fixes generated")
        
        # Step 4: QA validates the fixes
        print("✅ Step 4: QualityAssuranceAgent validating fixes...")
        qa_prompt = f"""
        Validate the proposed fixes and provide final assessment:
        
        ORIGINAL ISSUES:
        {reviewer_analysis}
        
        PROPOSED FIXES:
        {fixer_analysis}
        
        ORIGINAL CODE:
        {code_context}
        
        Please assess:
        1. Do the fixes completely address the identified issues?
        2. Are there any new issues introduced by the fixes?
        3. Is the code quality improved?
        4. Are the solutions robust and maintainable?
        5. What testing is needed?
        6. Overall recommendation (Approve/Needs Revision/Reject)
        
        Provide:
        - Fix-by-fix validation
        - Overall quality assessment  
        - Testing recommendations
        - Final approval status
        - Any additional concerns or suggestions
        """
        
        qa_analysis = self.qa_agent.analyze(qa_prompt)
        review_results["final_assessment"] = qa_analysis
        review_results["agent_workflow"].append({
            "agent": "QualityAssuranceAgent",
            "status": "completed",
            "summary": "Final validation and approval completed"
        })
        print("✅ Quality assurance validation completed")
        
        print("\n🎉 Multi-agent code review process completed successfully!")
        return review_results
    
    def _prepare_code_context(self, pr_data: Dict, files_data: List[Dict]) -> str:
        """Prepare formatted code context for agents"""
        context = []
        
        for file_data in files_data:
            filename = file_data.get("filename", "unknown")
            status = file_data.get("status", "modified")
            additions = file_data.get("additions", 0)
            deletions = file_data.get("deletions", 0)
            patch = file_data.get("patch", "")
            
            file_context = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📄 File: {filename}
📊 Status: {status} | Changes: +{additions} -{deletions}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{patch}

"""
            context.append(file_context)
        
        return "\n".join(context)
