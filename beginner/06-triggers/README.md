# 06 — Triggers

## Goal

Control **when** your workflow runs using different event triggers and branch filters.

## Concept Demonstrated

- `push` triggers on every commit pushed to a branch
- `pull_request` triggers when a PR is opened, updated, or synchronized
- Branch filters (`branches:`) limit which branches cause a trigger
- A single workflow can listen for **multiple events** at once
- Different events carry different context (e.g., `github.event_name`)

## Files

```
06-triggers/
├── .github/
│   └── workflows/
│       └── triggers.yml    ← the workflow
└── README.md               ← you are here
```

## How to Trigger It

This workflow responds to two different events — test both:

**Test `push` trigger:**
1. Push a commit directly to `main`.
2. The workflow fires with `event_name = push`.

**Test `pull_request` trigger:**
1. Create a new branch (e.g. `git checkout -b feature/test`).
2. Push a commit to that branch.
3. Open a pull request targeting `main`.
4. The workflow fires with `event_name = pull_request`.

## What to Observe

1. Run the workflow via a push to `main`. Note the event name in the log.
2. Run the workflow via a pull request. Note the different event name.
3. Try pushing to a branch called `experimental` — the workflow will **not** fire for a push to that branch (only `main` and `release/**` are allowed).

## Try It Yourself

- Add `workflow_dispatch:` as a third trigger. A "Run workflow" button will appear in the Actions tab.
- Change `branches: [main]` to `branches: [main, develop]`. Does pushing to `develop` now trigger it?
- Remove the `push:` block entirely. Does a direct push to `main` still run the workflow?
