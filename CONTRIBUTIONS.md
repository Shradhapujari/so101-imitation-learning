# Contributions

Who did what in P1. Update this file in every PR. Resume bullets and any paper credit come
from this file only, so list only work you did yourself.

Workstreams (from the team rules):

| Person | Workstream in P1 |
|---|---|
| Zeel Patel (ZP), lead | Arm build, calibration, recording SOP, recording demos |
| Mayuresh More (MM) | Training pipeline (ACT on Colab), statistical evaluation, running P2's QC tool on P1 data |
| Shradha Pujari (SP) | Trial protocol and scoring rubric, scoring trials from saved videos, failure analysis, generalization experiment |

Entries say when someone worked inside another person's workstream.

## Zeel Patel (ZP)

- Lead: owns scope, `docs/decisions.md` and merges.
- No work recorded yet.

## Mayuresh More (MM)

- **2026-11-29, initial scaffold (`eb43a7e`, on `main`).** Done before the team split, so it
  covers every workstream: README, plan, setup notes, recording SOP, evaluation protocol,
  failure-analysis template, model card template, the `scripts/` wrappers, and
  `eval/evaltool.py` with its tests. These are drafts. Each owner reviews and takes over
  the files in their workstream (see `.github/CODEOWNERS`).
  - In ZP's workstream: `docs/setup.md`, `docs/SOP.md`, `scripts/teleop.sh`, `scripts/record.sh`, `results/recording_log.csv`.
  - In SP's workstream: `docs/eval_protocol.md`, `docs/failure_analysis.md`, `scripts/eval.sh`, `results/trials.csv`, and the `schedule` command in `evaltool.py`.
  - In MM's workstream: `scripts/train.sh`, `docs/model_card.md`, and the statistics in `evaltool.py` (`report`, Wilson interval, Fisher exact test).
- **2026-11-29, team setup (branch `zp/chore/team-setup`).** Done for the lead (ZP):
  `CLAUDE.md`, `CODEOWNERS`, PR template, this file, `docs/STATUS.md`, `docs/handoff.md`,
  `docs/decisions.md`, pre-commit hooks, ruff config and CI.
- **2026-11-29, project plan (branch `zp/docs/plan`).** Done for the lead (ZP): `docs/plan.md`
  v2 (scope, week-by-week tasks for all three, milestones, interfaces, issue list) and the
  proposed decisions D2, D5 and D7–D10 in `docs/decisions.md`. The lead approves or changes them.
- **2026-11-30, split `eval/evaltool.py` by owner (#6).** Moved code without changing it:
  the `schedule` command and trials.csv schema to `eval/schedule.py` (SP's workstream), the
  `demos` command to `eval/demos.py` (ZP's workstream), the statistics and `report` to
  `eval/stats.py`, and shared helpers to `eval/common.py`. Output checked identical on 21
  command cases.
- **2026-11-30, provenance for results (#10).** `report` now starts with a provenance table
  (code commit, input SHA-256, UTC time); new `train-record` command writes
  `results/train/<run>.json`; new `rescore` command picks trials for the blind second scorer
  (D8). Shared provenance helpers added to `eval/common.py`. 11 new tests.
- **2026-11-30, `train.sh` for LeRobot v0.7.0 and Trackio (#8).** Trackio logging with the
  team's run names, `RAN_BY`, `SEED` and Trackio settings in my section of `scripts/config.sh`,
  a `CHECK_ONLY=1` argument check (`scripts/check_train_args.py`), and the model card template
  updated for v0.7.0 (`lerobot-rollout`, D4 names, one seed, provenance rows).
- **2026-11-30, Colab training pipeline notebook (#12).** `notebooks/train_act_colab.ipynb`:
  installs LeRobot v0.7.0, pins the dataset commit, checks and runs `scripts/train.sh`, measures
  seconds per 1k steps from the training log, loads the pushed model back and runs one
  inference step, and writes `results/train/<run>.json`. Every cell was run locally on a small
  cached dataset with the Hub steps replaced.
- **2026-11-30, pipeline test run on Colab (#12).** Created the Hugging Face org `MSZ-Robotics`.
  Ran the notebook on a T4: `MSZ-Robotics/act_pipeline_test` trained for 2000 steps, was pushed
  and loaded back; 575.5 s per 1k steps measured. Found that Trackio Spaces need a paid plan on
  organizations (HTTP 402), so the run's curves were kept from Colab's local database.
- **2026-11-29, not yet committed:** an audit of the scripts against LeRobot v0.7.0, and a
  prototype demo-quality checker that belongs to P2. Both are described in `docs/handoff.md`
  and go to their owners through issues.

## Shradha Pujari (SP)

- No work recorded yet.
