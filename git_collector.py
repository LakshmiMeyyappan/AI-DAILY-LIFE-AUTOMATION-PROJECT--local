import subprocess
import os
import requests

def get_git_username():
    """
    Production-level username discovery:
    1. Check local config file (user-provided)
    2. Auto-detect from system Git configuration
    3. Fallback to a default or ask user
    """
    # 1. Check if user provided a specific name in a file
    if os.path.exists("github_user.txt"):
        with open("github_user.txt", "r") as f:
            return f.read().strip()

    # 2. Try to auto-detect from local Git config
    try:
        # This command reads the 'user.name' set in the user's Windows/Mac system
        username = subprocess.check_output(
            ["git", "config", "user.name"], 
            stderr=subprocess.STDOUT
        ).decode("utf-8").strip()
        if username:
            return username
    except:
        pass

    # 3. Last resort fallback
    return "Unknown_User"

def get_local_activity(max_commits=5):
    """Scans the current folder's .git history."""
    try:
        if not os.path.exists(".git"):
            return []
        
        log = subprocess.check_output(
            ["git", "log", f"-n {max_commits}", "--pretty=format:%s"],
            shell=True
        ).decode("utf-8").strip()
        return log.split("\n") if log else []
    except:
        return []

def get_global_activity(username):
    """Fetches public activity from GitHub API for any username."""
    if username == "Unknown_User":
        return []
    
    url = f"https://api.github.com/users/{username}/events/public"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            events = response.json()
            return [e['payload']['commits'][0]['message'] 
                    for e in events if e['type'] == 'PushEvent' and 'commits' in e['payload']]
    except:
        return []
    return []

def get_combined_git_data():
    """The Hybrid Engine: Combines everything for the AI."""
    username = get_git_username()
    local_data = get_local_activity()
    global_data = get_global_activity(username)
    
    # Combine and remove duplicates
    all_activity = list(set(local_data + global_data))
    
    return {
        "username": username,
        "activity": all_activity if all_activity else ["No recent activity found."]
    }

if __name__ == "__main__":
    data = get_combined_git_data()
    print(f"Detected User: {data['username']}")
    print(f"Recent Activity: {data['activity']}")