# GitHub Repository Health Checker

A simple CLI tool to analyze a GitHub repository's health by checking for essential files and summarizing recent commit activity.

## Features
- Checks for the presence of `README.md`, `LICENSE`, and `.gitignore`.
- Summarizes the last 10 commits, including the date and message of the most recent commit.
- Simple and easy to use via the command line.

## Requirements
- Python 3.x
- `requests` library

## Installation
```bash
pip install requests
```

## Usage
```bash
python github_health_checker.py <repository_url>
```
Example:
```bash
python github_health_checker.py https://github.com/owner/repo
```
