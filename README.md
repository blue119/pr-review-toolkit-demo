# pr-review-toolkit-demo

A minimal Python repo to demonstrate **PR Review Toolkit** (Claude plugin) prompts.

Plugin page: https://claude.com/plugins/pr-review-toolkit

Reference (external): PR Review Toolkit README in `anthropics/claude-code`:
https://raw.githubusercontent.com/anthropics/claude-code/main/plugins/pr-review-toolkit/README.md

## What this repo is

This repo contains intentionally review-worthy patterns (e.g., silent failure fallback, weak invariants, and opportunities to simplify code) so you can try targeted review prompts.

## Run tests

```bash
python -m pip install -U pytest
pytest
```

## Prompt examples (from the toolkit README)

### Test coverage
```text
Check if the tests are thorough
```

### Silent failures / error handling
```text
Review the error handling
```

### Comment accuracy
```text
Check if the comments are accurate
```

### Type design
```text
Analyze type design in this PR
```

### General review before commit
```text
Review this code before I commit
```

### Simplification
```text
Simplify this code
```

## Comprehensive PR review (multi-aspect)
```text
I'm ready to create this PR. Please:
1. Review test coverage
2. Check for silent failures
3. Verify code comments are accurate
4. Review any new types
5. General code review
```

## Notes

- The plugin agents provide structured output; see the upstream README for details.
- This demo repo is intentionally small; in real usage, focus agents on the PR diff / changed files.
