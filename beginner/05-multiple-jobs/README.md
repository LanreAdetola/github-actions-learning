# 05 — Multiple Jobs

## Goal

See how **multiple jobs run in parallel** inside a single workflow, and how to make one job **depend on** another.

## Concept Demonstrated

- A workflow can contain multiple jobs
- By default, jobs run **in parallel** (simultaneously, on separate runners)
- Use `needs:` to make a job wait for another job to succeed first
- Each job runs on its own fresh machine — they don't share files or state

## Files

```
05-multiple-jobs/
├── .github/
│   └── workflows/
│       └── jobs.yml        ← the workflow
└── README.md               ← you are here
```

## How to Trigger It

Push any commit to the repository.

## What to Observe

1. Open the **"Multiple Jobs"** run in the Actions tab.
2. You should see a visual graph showing the jobs and their dependencies.
3. `job-a` and `job-b` start **at the same time** — they are independent.
4. `job-c` only starts after **both** `job-a` and `job-b` have succeeded.
5. Click each job to see its individual log — each one ran on a separate machine.

## Key Insight

Because each job runs on a fresh runner, a file created in `job-a` does **not** exist in `job-b` or `job-c`. To share files between jobs you'd use Artifacts — but that's an advanced topic for later.

## Try It Yourself

- Add a fourth job that also runs in parallel with `job-a` and `job-b`.
- Make `job-b` fail (add `exit 1`). Does `job-c` still run?
- Add `needs: [job-a]` to `job-b`. Now do they still run in parallel?
