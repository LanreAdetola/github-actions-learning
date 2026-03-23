# 02 — Multiple Steps

## Goal

Understand how steps execute **in sequence** and how a **failing step stops the job**.

## Concept Demonstrated

- Steps run one after another — order matters
- If a step exits with an error, all subsequent steps are skipped
- Each step gets a name that appears in the Actions UI
- You can run multiple shell commands inside a single step

## Files

```
02-multiple-steps/
├── .github/
│   └── workflows/
│       └── steps.yml       ← the workflow
└── README.md               ← you are here
```

## How to Trigger It

Push any commit to the repository.

## What to Observe

1. Open the **Actions** tab and find the **"Multiple Steps"** run.
2. Notice the steps execute one by one — you can see each one complete before the next begins.
3. Step **"Step 3 (intentional failure)"** will fail — its exit code is `1`.
4. Step **"Step 4 (this will be skipped)"** is never reached.
5. The job shows a ❌ because one step failed.

## Try It Yourself

- Remove the `exit 1` line from Step 3. Do all steps now pass?
- Add `continue-on-error: true` below the `run:` of Step 3. Does Step 4 run now?
- Swap Step 2 and Step 3. What changes?
