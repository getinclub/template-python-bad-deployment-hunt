# Challenge: The Bad Deployment Hunt (Binary Search)

Welcome to your GetIn Club Sandbox!

## P1 INCIDENT: Production Latency Spike

**SRE Team:** "At 02:00 UTC, our API p99 latency jumped from 50ms to 800ms. We know the bug was introduced in one of the last 500 deployments. We have an internal API `check_deployment(commit_id)` that tells us if a specific commit is **bad** (has latency) or **good** (healthy).

**Constraint:** The CI/CD system will rate-limit us if we make more than **20 API calls**. Find the exact bad commit without checking them one by one."

## The Logic

Deployments are chronological. Once a bad commit is introduced, all subsequent deployments are also bad.

The history is a sorted boolean array: `[Good, Good, Good, Bad, Bad, Bad]`.

Your task: find the **first Bad** commit using the minimum number of API calls.

## The Task

Implement `find_bad_deployment` in `solver.py` using **binary search**.

### Rules

1. Use `check_deployment(commit_id)` from `incident.py` — do not modify that file.
2. Return the commit ID of the first bad deployment (1–500).
3. Stay within the **20 API call** limit.
4. Do not hardcode answers — `_BAD_COMMIT` is randomized on each run.

### Hints

- If `check_deployment(mid)` is **True**, the bad commit is at `mid` or **earlier**.
- If `check_deployment(mid)` is **False**, the bad commit is strictly **after** `mid`.

### Files

| File | Role |
|------|------|
| `incident.py` | Mock monitoring API (do not modify) |
| `solver.py` | Your binary search implementation |
| `run.py` | Local runner with performance comparison |

## Try It Locally

```bash
pip install -r requirements.txt
python run.py          # See the "9 vs 342" wow moment
pytest -v              # CI test suite
```

## Your Workflow

1. Open `solver.py` and implement binary search.
2. Run `python run.py` and `pytest -v` locally.
3. Commit, push to a branch, and open a Pull Request against `main`.

Our automated CI pipeline will grade your Pull Request instantly!

## Want the full experience?

Finding the bad commit is just step one. Step up to the **"Full Incident Response & Root Cause Analysis"** simulation, where you'll read actual stack traces, write the rollback script, communicate with stakeholders in a mock Slack war room, and write the post-mortem.
