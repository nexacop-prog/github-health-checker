
import argparse
import requests
import datetime

def get_repo_info(owner, repo_name):
    url = f"https://api.github.com/repos/{owner}/{repo_name}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def get_commit_activity(owner, repo_name):
    url = f"https://api.github.com/repos/{owner}/{repo_name}/commits"
    response = requests.get(url, params={'per_page': 10}) # Get last 10 commits
    response.raise_for_status()
    commits = response.json()
    return commits

def check_files(owner, repo_name, files):
    found_files = {}
    for file in files:
        url = f"https://api.github.com/repos/{owner}/{repo_name}/contents/{file}"
        response = requests.get(url)
        found_files[file] = response.status_code == 200
    return found_files

def main():
    parser = argparse.ArgumentParser(description="GitHub Repository Health Checker CLI tool.")
    parser.add_argument("repo_url", help="URL of the GitHub repository (e.g., https://github.com/owner/repo)")
    args = parser.parse_args()

    try:
        parts = args.repo_url.strip('/').split('/')
        owner = parts[-2]
        repo_name = parts[-1]

        print(f"\n--- Checking Repository: {owner}/{repo_name} ---")

        # Check for essential files
        essential_files = ["README.md", "LICENSE", ".gitignore"]
        file_status = check_files(owner, repo_name, essential_files)
        print("\nEssential Files Status:")
        for file, found in file_status.items():
            print(f"  - {file}: {'Found' if found else 'Missing'}")

        # Get commit activity
        commits = get_commit_activity(owner, repo_name)
        if commits:
            print(f"\nRecent Commit Activity (Last {len(commits)} commits):")
            latest_commit_date = datetime.datetime.strptime(commits[0]['commit']['author']['date'], "%Y-%m-%dT%H:%M:%SZ")
            print(f"  - Total recent commits: {len(commits)}")
            print(f"  - Last commit date: {latest_commit_date.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"  - Last commit message: {commits[0]['commit']['message'].splitlines()[0]}")
        else:
            print("\nNo recent commit activity found.")

    except requests.exceptions.RequestException as e:
        print(f"Error connecting to GitHub API: {e}")
    except IndexError:
        print("Invalid GitHub repository URL format. Please use: https://github.com/owner/repo")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
