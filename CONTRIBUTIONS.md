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
- **2026-11-30, decisions (#1).** Accepted D1–D4 and D6–D10 as lead. Chose no Trackio Space for D2 (local database copied off Colab), accepted Colab's Python 3.13 in D1, and set `<hf-org>` to `MSZ-Robotics` in D4.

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
- **2026-11-29, not yet committed:** an audit of the scripts against LeRobot v0.7.0, and a
  prototype demo-quality checker that belongs to P2. Both are described in `docs/handoff.md`
  and go to their owners through issues.

## Shradha Pujari (SP)

- **2026-11-30, `eval.sh` for LeRobot v0.7.0 (#14, SP-4).** Switched `scripts/eval.sh` to `lerobot-rollout --strategy.type=episodic` (D3), starting from MM's audit patch: `--dataset.no_stamp=true`, D4 eval dataset names (`eval_<experiment>_<condition>`, checked by the script), and the → / ← / Esc keys in the usage. Added `CHECK_ONLY=1` and `scripts/check_rollout_args.py`, following ZP's `check_record_args.py` from ZP-3: it parses the flags with lerobot-rollout's own config, loads the policy config and applies rollout's camera-name check, without an arm. Checked against `MSZ-Robotics/act_pipeline_test` on LeRobot v0.7.0 (`410c095e`, Python 3.12.14, macOS). Updated the README's eval example.
- **2026-12-11, README and ARCHITECTURE.md.** Added `ARCHITECTURE.md` (pipeline diagram, data flow, modules, guard rails), restructured the README (task, tech stack, folder layout, setup, reproduce, PR and commit workflow, ownership) and added CI's non-blocking `docs-check` job with its PR checklist item. Results and failure sections keep their `TODO(measure)` placeholders for #27.
