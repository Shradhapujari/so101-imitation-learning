# Handoff

Updated at the end of every session. Newest session at the top.

## 2026-11-30 · driver: ZP

### Done
- Opened the setup PR (#28) from my account, Shradha requested as reviewer. CI hasn't run on it yet; asked Mayuresh on the PR to check that Actions are enabled.
- ZP-1 (#1): D1–D4 and D6–D10 accepted, committed on `zp/docs/plan` (`docs(decisions): accept D1-D4 and D6-D10 as lead`). D2: no Trackio Space, the local database is copied off Colab. D1: Colab's Python 3.13 accepted. D4: `<hf-org>` = `MSZ-Robotics`.
- ZP-3 (#7) on `zp/fix/lerobot-v070`: setup.md for v0.7.0, `--dataset.no_stamp=true` and `CHECK_ONLY=1` in record.sh, `scripts/check_record_args.py`, clean set renamed, W&B key out of `.env.example`. Argument check passes with fake ports on LeRobot v0.7.0 (`410c095e`, Python 3.12.8, Windows), in about 40 s, and creates no dataset folder.

### Next
- Setup PR merges → rebase `zp/docs/plan` onto `main`, push with `--force-with-lease`, open the plan PR.
- Plan merges → `git rebase --onto origin/main 278c7fa zp/fix/lerobot-v070`, open the ZP-3 PR. `CONTRIBUTIONS.md` will need a small conflict fix there (both branches add a ZP line).
- ZP-2 (#2) once the parts are on hand: power supplies first.

### Blockers
- Setup PR: Shradha's review and CI.
- Hardware state still to post on #2.

## 2026-11-29 · driver: MM

### Done
- Team setup on branch `zp/chore/team-setup`, done for the lead (ZP): team `CLAUDE.md`, `.github/CODEOWNERS`, PR template, `CONTRIBUTIONS.md`, `docs/STATUS.md`, `docs/decisions.md`, this file, `.gitignore` and `.env.example`, pre-commit hooks (gitleaks, ruff lint and format, file checks) and a CI workflow.
- Plan v2 on branch `zp/docs/plan`: `docs/plan.md` rewritten with scope, decisions, a week-by-week task table for ZP, MM and SP, milestones, interfaces and 27 issues. Proposed decisions D2, D5 and D7–D10 added to `docs/decisions.md`. `PLAN.md` now points to `docs/plan.md`.
- ZP (`zeelpatel2`) and SP (`Shradhapujari`) invited to the GitHub repo with write access.
- 2026-11-30: the repo moved to `Robotics Projects/SO-101/so101-imitation-learning` on Mayuresh's machine. Files that aren't in git (PR texts, the team kickoff, notes, the prototype) sit beside it in `SO-101/`; see `SO-101/README.md`.
- Both branches pushed. Issues #1–#27 created from plan section 6, with "Blocked by" links. MM's 8 issues are assigned to MM; ZP's and SP's can't be assigned until they accept the repo invitations. PR texts are in `/tmp/pr-zp-chore-team-setup.md` and `/tmp/pr-zp-docs-plan.md`.

### Next
- ZP and SP accept the repo invitations; then assign their issues:
  `gh issue edit 1 2 7 9 11 13 15 16 20 21 27 --add-assignee zeelpatel2` and
  `gh issue edit 3 4 5 14 17 22 23 26 --add-assignee Shradhapujari`.
- ZP opens the setup PR from their own account; a reviewer who is not ZP approves; ZP merges with "Rebase and merge".
- ZP opens the plan PR after the setup PR merges, then marks D1–D10 Accepted (#1).

### Blockers
- `<github-org>`, `<hf-org>` and `<wandb-team>` are still placeholders.
- Labels, milestones and branch protection wait for MM's yes.

### Parked work (MM, not committed)
- **LeRobot v0.7.0 audit**, in `git stash` as "MM 2026-11-29: LeRobot v0.7.0 audit…". Run `git stash show -p` to see it. It touches:
  - ZP's files: `scripts/record.sh` (add `--dataset.no_stamp=true`), `docs/setup.md` (Python 3.12, `git checkout v0.7.0`, install extras).
  - SP's file: `scripts/eval.sh` (switch to `lerobot-rollout --strategy.type=episodic`).
  - MM's files: `scripts/train.sh` (Trackio flags, optional policy argument), `docs/model_card.md`.
  - Shared: `scripts/config.sh` (Trackio variables), `README.md`. Its `PLAN.md` change is obsolete now that `PLAN.md` points to `docs/plan.md`.
  These are issues ZP-3 (ZP), SP-4 (SP) and MM-3 (MM) in `docs/plan.md`. Don't apply the stash to a branch as a whole.
- **Demo-quality prototype**, outside the repo in `../prototypes/demo_quality/` (with its results on `lerobot/svla_so101_pickplace`). It overlaps P2's rule-based checks (ZP's P2 workstream), so it stays out of this repo. Its findings go to P2 as an issue (MM to file it, after asking).
- Outside the repo: LeRobot v0.7.0 checkout in `~/lerobot`, conda env `lerobot` (pre-commit is installed in it).
