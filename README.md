# 🚀 GitHub Actions Learning

A hands-on, beginner-friendly repository for mastering **GitHub Actions** step by step.

Each example lives in its own folder and focuses on **one concept at a time** — no noise, no fluff, just the essentials.

---

## 📁 Repository Structure

```
beginner/
├── 01-hello-workflow          # Your very first workflow
├── 02-multiple-steps          # Sequential steps and failure behaviour
├── 03-run-code                # Running real Python (and C#) code
├── 04-environment-variables   # Global and step-level env vars
├── 05-multiple-jobs           # Parallel job execution
└── 06-triggers                # push vs pull_request, branch filters
```

---

## 🗺️ Recommended Learning Order

Work through the folders **in order** — each one builds on the previous.

| # | Folder | Concept |
|---|--------|---------|
| 1 | `01-hello-workflow` | What a workflow looks like; how to trigger it |
| 2 | `02-multiple-steps` | Steps run in sequence; a failure stops the rest |
| 3 | `03-run-code` | Running scripts inside a workflow |
| 4 | `04-environment-variables` | Passing data into steps with env vars |
| 5 | `05-multiple-jobs` | Jobs run in parallel by default |
| 6 | `06-triggers` | Controlling *when* a workflow fires |

---

## 🧪 How to Use This Repo

1. **Fork** this repository to your own GitHub account.
2. Open a folder, read its `README.md`, then look at the workflow YAML.
3. Push a commit (or open a pull request) to trigger the workflow.
4. Go to the **Actions** tab in your fork and watch the run.
5. Read the logs carefully — they are your best learning tool.

---

## 💡 Learning Tips

- **Break things on purpose.** Introduce a typo, flip a condition, rename a step. Seeing a failure is just as valuable as seeing a success.
- **Read every log line.** GitHub Actions prints exactly what ran and what the output was.
- **Change one thing at a time.** Small experiments give clear feedback.
- **Use the Actions tab heavily.** Re-running jobs, downloading logs, and inspecting step output are all there.

---

## 📚 Further Reading

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Workflow syntax reference](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)
- [Events that trigger workflows](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows)

---

Happy automating! 🎉
