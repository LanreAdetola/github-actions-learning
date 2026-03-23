"""
A simple Python script executed by the GitHub Actions workflow.
"""

def greet(name: str) -> str:
    return f"Hello, {name}! 👋"


if __name__ == "__main__":
    print(greet("GitHub Actions"))
    print("Python is running inside the workflow runner.")

    numbers = [1, 2, 3, 4, 5]
    total = sum(numbers)
    print(f"Quick maths check: sum of {numbers} = {total}")
