# Architecture

How data moves from the arm to the results table. Read top to bottom; each section is one
stage of the pipeline.

> **One sentence:** thin Bash wrappers drive LeRobot's CLIs, the Hugging Face Hub is the only
> place data and models live, and a stdlib-only Python tool turns scored trials into statistics.

---

## 🗺️ System overview

```mermaid
flowchart LR
    subgraph LAB["🏠 Lab machine (ZP at the arm)"]
        L[Leader arm] -->|teleop| F[Follower arm]
        C[Wrist + front cameras] --> REC
        CFG[scripts/config.sh<br/>ports · cameras · timing] -.-> REC
        CFG -.-> EVAL
        REC[scripts/record.sh<br/>lerobot-record]
        EVAL[scripts/eval.sh<br/>lerobot-rollout]
        F --> REC
        F <--> EVAL
    end

    subgraph HUB["☁️ Hugging Face Hub · MSZ-Robotics"]
        DS[(Datasets<br/>so101_cube_to_bowl_clean / _sloppy)]
        M[(Models<br/>act_clean50 / act_sloppy50)]
        ED[(Eval datasets<br/>eval_EXPERIMENT_CONDITION)]
    end

    subgraph GPU["🧠 Colab / Kaggle GPU"]
        TR[scripts/train.sh<br/>lerobot-train · ACT]
        TK[(Trackio local DB)]
        TR --> TK
    end

    subgraph REPO["📁 This repo"]
        SCH[evaltool.py schedule]
        T[results/trials.csv]
        RL[results/recording_log.csv]
        REP[evaltool.py report]
        R[results/RESULTS.md]
        SCH --> T --> REP --> R
        RL --> DEM[evaltool.py demos]
    end

    REC --> DS
    REC -. per-demo notes .-> RL
    DS --> TR --> M
    M --> EVAL --> ED
    SCH -. trial order .-> EVAL
    ED -->|SP scores each video| T
    DS -. P1 → P2 interface .-> QC[robot-demo-qc<br/>demo-qc scan]
```

---

## 🔄 Data flow, stage by stage

| # | Stage | Command | Reads | Writes | Owner |
|---|---|---|---|---|---|
| 1 | Teleoperate (practice) | `scripts/teleop.sh` | leader arm | follower motion only | ZP |
| 2 | Record demos | `scripts/record.sh <name> <n>` | leader, follower, 2 cameras | Hub dataset; a row per demo in `recording_log.csv` | ZP |
| 3 | Check demos | `evaltool.py demos` | `recording_log.csv` | episodes per spot, re-records, flaw tags | ZP |
| 4 | Train | `scripts/train.sh <dataset> <run>` | Hub dataset | Hub model, `configs/train_config.json`, Trackio DB | MM |
| 5 | Schedule trials | `evaltool.py schedule` | conditions, seed | randomised, balanced rows in `trials.csv` | SP |
| 6 | Dry-run flags | `CHECK_ONLY=1 scripts/eval.sh ...` | policy config on the Hub | pass/fail, no arm touched | SP |
| 7 | Run trials | `scripts/eval.sh <policy> <exp>_<cond> <n>` | Hub model, follower, cameras | Hub eval dataset (one video per trial) | ZP runs |
| 8 | Score | by hand, from video | eval dataset | `outcome`, `failure_mode` in `trials.csv` | SP (MM rescores 10) |
| 9 | Report | `evaltool.py report` | `trials.csv` | `RESULTS.md`: Wilson CI, Fisher exact | MM |

Rule: no number reaches the README unless step 9 wrote it.

---

## 🧩 Core modules

### `scripts/config.sh` — single source of machine settings
- Sourced by every other script; never run directly.
- Holds ports, arm IDs, camera indices, task string, episode/eval time limits, training device.
- `require VAR...` stops with a clear message if a value is still `CHANGE_ME`.
- `run cmd...` prints the exact command before running it, so flags land in terminal history.

### `scripts/{teleop,record,train,eval}.sh` — LeRobot wrappers
- Each one maps to one LeRobot CLI and adds only fixed flags from `config.sh`.
- Extra arguments pass straight through (`"$@"`), so new LeRobot flags need no script change.
- `eval.sh` also enforces the D4 eval-name format (`quality_*` / `generalization_*`) and adds the `eval_` prefix.

### `scripts/check_rollout_args.py` — eval dry run
- Parses `eval.sh`'s flags with `lerobot-rollout`'s own config class and loads the policy config.
- Applies rollout's camera-name check against the policy's image inputs.
- Opens no port, reads no camera, loads no weights. Catches flag mistakes before arm time is spent.

### `eval/evaltool.py` — scheduling and statistics (stdlib only)

| Subcommand | Does |
|---|---|
| `schedule` | appends a balanced, randomised trial order: one block = every spot once, in random order; conditions alternate ABBA across rounds |
| `report` | summary, success by spot, failure modes, pairwise comparisons → Markdown |
| `demos` | summarises `recording_log.csv` |

Tests: `eval/test_evaltool.py`, run by CI.

### `results/` — the contract between stages

| File | Row = | Written by | Read by |
|---|---|---|---|
| `recording_log.csv` | one demo | recorder (ZP) | `evaltool demos` |
| `trials.csv` | one trial | `schedule`, then scorer (SP) | `evaltool report` |
| `RESULTS.md` | generated | `evaltool report` | README |

`trials.csv` columns: `order, experiment, condition, trial, spot, outcome, failure_mode, duration_s, video_ref, notes`.

---

## 🔌 How components interact

- **Scripts ↔ LeRobot:** CLI only. Pinned to v0.7.0 ([D1](docs/decisions.md)); if a flag breaks, fix the wrapper and log it in `NOTES.md`.
- **Lab ↔ GPU:** never direct. The Hub is the handoff: the lab pushes datasets, Colab pulls them and pushes models back.
- **Trials ↔ scoring:** decoupled on purpose ([D8](docs/decisions.md)). ZP runs the arm, SP scores from saved video later, MM rescores a sample blind.
- **P1 ↔ P2:** P1's Hub datasets are the interface; `robot-demo-qc` scans them. Changing dataset format needs the P2 lead's review.
- **Repo ↔ big files:** none in git. `.gitignore` blocks videos, weights, datasets; pre-commit blocks files over 1 MB.

---

## 🛡️ Guard rails

| Risk | Guard |
|---|---|
| Wrong servo voltage burns motors | labelled supplies ([docs/setup.md](docs/setup.md) §0) |
| Motors move with nobody watching | motor commands only with ZP present |
| Bad eval flags waste arm time | `CHECK_ONLY=1` dry run |
| Leaked tokens | `.env` git-ignored, gitleaks in pre-commit and CI |
| Hand-typed or cherry-picked numbers | results only via `evaltool report` |
| Protocol drift mid-experiment | protocol fixed in [D5](docs/decisions.md); changes need a new entry |
