"""
Reads environment variables set by the GitHub Actions workflow.
Run by the 'Run Python (reads env vars)' step.
"""

import os

# Custom variables defined in the workflow's 'env:' block
app_name = os.environ.get("APP_NAME", "not set")
greeting = os.environ.get("GREETING", "not set")
environment = os.environ.get("ENVIRONMENT", "not set")

# Built-in variables injected automatically by GitHub Actions
repo = os.environ.get("GITHUB_REPOSITORY", "not set")
sha = os.environ.get("GITHUB_SHA", "not set")
runner_os = os.environ.get("RUNNER_OS", "not set")

print("=== Custom variables from workflow ===")
print(f"  APP_NAME    : {app_name}")
print(f"  GREETING    : {greeting}")
print(f"  ENVIRONMENT : {environment}")

print("\n=== GitHub built-in variables ===")
print(f"  GITHUB_REPOSITORY : {repo}")
print(f"  GITHUB_SHA        : {sha[:7]}...")   # trim to 7 chars like git does
print(f"  RUNNER_OS         : {runner_os}")
