# 01 — Hello Workflow

## Goal

Run your very first GitHub Actions workflow. It does one thing: print a message to the log.

## Concept Demonstrated

- What a workflow file looks like
- The three key parts of every workflow: **name**, **trigger (`on`)**, and **jobs**
- How to use `echo` to print output in a step
- Where workflow files must live (`.github/workflows/`)

## Files

```
01-hello-workflow/
├── .github/
│   └── workflows/
│       └── hello.yml       ← the workflow
└── README.md               ← you are here
```

## How to Trigger It

Push any commit to your repository. The workflow listens for `push` events on **any branch**.

## What to Observe

1. Go to the **Actions** tab of your repository.
2. Click on the most recent run named **"Hello Workflow"**.
3. Expand the **"Say hello"** step.
4. You should see:

   ```
   Hello from GitHub Actions! 👋
   The workflow was triggered by: push
   ```

## Try It Yourself

- Change the message in the `echo` command and push again.
- Add a second `echo` line to the same step.
- What happens if you delete the `name:` field from the workflow?
