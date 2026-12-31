# Contributor Quickstart

Welcome to Rellune. You only need to work with a fork and a short-lived branch;
you do not need to manage the project's internal Alpha, Beta, or Main branches.

## 1. Find or discuss a task

- Check open Issues and the Rellune Project board.
- For a new idea, open an Issue or Discussion before starting a large change.
- Ask to be assigned to an Issue when coordination is needed.

## 2. Fork and clone

1. Fork `totalbrain/rellune` on GitHub.
2. Clone your fork:
   ```bash
   git clone https://github.com/<your-account>/rellune.git
   cd rellune
   git remote add upstream https://github.com/totalbrain/rellune.git
   ```

## 3. Create a work branch from develop

```bash
git fetch upstream
git switch -c docs/my-change upstream/develop
```

Choose a prefix that matches the work:

- `feature/<name>` — feature or capability.
- `fix/<name>` — bug fix.
- `test/<name>` — tests and fixtures.
- `docs/<name>` — documentation, policies, runbooks, workflows.
- `chore/<name>` — maintenance.

## 4. Make a focused change

- Keep the PR focused and explain why the change is needed.
- If documentation changes a developer procedure, check the related commands,
  scripts, CI, and templates.
- If documentation changes expected product behavior or a data contract,
  include the corresponding implementation and tests, or clearly mark the
  behavior as proposed/not implemented.
- Use synthetic or demonstrably sanitized fixtures only. Never commit real
  conversation exports, secrets, or private user data.

## 5. Validate and open a PR

Run the checks relevant to your change. For product code, the current baseline
includes:

```bash
python -m unittest discover -s tests -v
python -m compileall -q rellune_importer tests
```

Push your branch and open a Pull Request from your fork to
`totalbrain/rellune:develop`. Include:
- purpose and linked Issue;
- affected code, docs, tests, workflows, and user-facing behavior;
- commands/tests run and their result;
- privacy, security, migration, and compatibility impact.

The maintainers review and promote accepted work to candidate branches. After
the PR is merged, your short-lived branch can be deleted.
