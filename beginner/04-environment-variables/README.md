# 04 — Environment Variables

## Goal

Learn how to pass **environment variables** into your workflow steps — both globally and per-step.

## Concept Demonstrated

- `env` set at the **workflow level** is available to every job and step
- `env` set at the **job level** is available to all steps in that job
- `env` set at the **step level** overrides wider-scoped variables for that step only
- GitHub provides many **built-in variables** (like `GITHUB_REPOSITORY`, `GITHUB_SHA`) automatically
- Variables are accessed with `$VARIABLE_NAME` in shell commands or `${{ env.VARIABLE_NAME }}` in YAML expressions

## Files

```
04-environment-variables/
├── .github/
│   └── workflows/
│       └── env-vars.yml    ← the workflow
├── print_env.py            ← Python script that reads env vars
└── README.md               ← you are here
```

## How to Trigger It

Push any commit to the repository.

## What to Observe

1. Open the **"Environment Variables"** run in the Actions tab.
2. In the **"Print workflow-level variable"** step, you'll see `APP_NAME`.
3. In the **"Print step-level override"** step, the `GREETING` variable has a different value than the global one.
4. In the **"Run Python (reads env vars)"** step, you'll see both your custom variables and GitHub's built-in ones.

## Try It Yourself

- Add a new global `env` variable and print it from Python.
- Override a global variable at the step level. Does the step see the new value?
- Try printing `${{ secrets.GITHUB_TOKEN }}` — notice GitHub automatically masks it in the logs.
