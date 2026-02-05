AI Daily Work Assistant 
***********************

An intelligent productivity tool that analyzes your local Git history, GitHub activity, and time logs to generate a professional daily work report and a focused plan for the next day.

How to Set Up
*************
To ensure the assistant works correctly on your machine, please follow these steps:

1. API Configuration
When you first run the application, it will automatically create two configuration files:

api_key.txt: Open this file and paste your Groq API Key.

github_user.txt: Open this file and enter your GitHub Username to track your global contributions.

2. Local Tracking
The assistant uses Git to track your local progress. Ensure you have initialized Git in your project folder:

Bash
git init
git add .
git commit -m "Initial commit"

3. Usage
The assistant is Time-Aware:

Before 4:00 PM: It runs the Morning Briefing to help you plan your day.

After 4:00 PM: It runs the Nightly Analysis to summarize your accomplishments.

Tech Stack
**********
AI Framework: CrewAI (utilizing specialized Agents)

LLM: Groq (Llama 3 models)

Voice: pyttsx3 for audio feedback

Version Control: Hybrid Git Tracking (Local + GitHub API)

Project Structure
******************
main.py: The main entry point with automated scheduling.

crew_runner.py: Logic for AI Agent coordination.

collectors/: Modules for gathering data from VS Code, Terminal, and Git.

reports/: Folder where your generated daily plans are saved.