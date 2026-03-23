# 03 — Run Code

## Goal

Execute **real code** (Python and C#) inside a GitHub Actions workflow.

## Concept Demonstrated

- GitHub-hosted runners come with many languages pre-installed (Python 3, .NET SDK, etc.)
- You can run script files that exist in your repository
- `actions/checkout` is the standard action for getting your code onto the runner

## Files

```
03-run-code/
├── .github/
│   └── workflows/
│       └── run-code.yml    ← the workflow
├── hello.py                ← Python script
├── HelloWorld.cs           ← C# source file
└── README.md               ← you are here
```

## How to Trigger It

Push any commit to the repository.

## What to Observe

1. Open the **Actions** tab and find the **"Run Code"** workflow.
2. Expand the **"Run Python script"** step — you should see the output of `hello.py`.
3. Expand the **"Compile and run C#"** step — you should see the output of the C# console app.
4. Notice that `actions/checkout` is the very first step — without it, the runner has no access to your files.

## What is `actions/checkout`?

It's a pre-built action maintained by GitHub. It clones your repository onto the runner so your files are available. Without it, your workflow runs on a blank machine with no access to your code.

## Try It Yourself

- Edit `hello.py` to print something different, then push.
- Add a second Python file and add a step to run it.
- What happens if you remove the `actions/checkout` step and try to run the Python script?
