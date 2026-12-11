# SO-101 teleoperation and imitation learning

<!-- Replace with a 5–10 s GIF: the policy putting the cube in the bowl on its own. -->
![Policy running autonomously](media/gifs/demo.gif)

Team of 3. We teleoperated a low-cost 6-DOF SO-101 arm to record 50 pick-and-place demos,
trained an ACT policy with [LeRobot](https://github.com/huggingface/lerobot), and measured how
demo quality changes its success rate.

**Headline:** a policy trained on clean demos succeeded in **TODO(measure)/20** trials, and one
trained on deliberately sloppy demos succeeded in **TODO(measure)/20** (Fisher exact p = TODO(measure)).

> **TL;DR**
> 🎮 record demos → ☁️ push to Hugging Face → 🧠 train ACT on Colab → 🤖 run trials → 🎥 score videos → 📊 `evaltool report`
>
> How the pieces fit: [ARCHITECTURE.md](ARCHITECTURE.md)

| | Link |
|---|---|
| Clean dataset (50 episodes) | [MSZ-Robotics/so101_cube_to_bowl_clean](https://huggingface.co/datasets/MSZ-Robotics/so101_cube_to_bowl_clean) |
| Sloppy dataset (50 episodes) | [MSZ-Robotics/so101_cube_to_bowl_sloppy](https://huggingface.co/datasets/MSZ-Robotics/so101_cube_to_bowl_sloppy) |
| Trained ACT model | [MSZ-Robotics/act_clean50](https://huggingface.co/MSZ-Robotics/act_clean50) |
| Video (60–90 s) | _link_ |
| Training curves | Trackio screenshots (no Space, see [D2](docs/decisions.md)) |

---

## 📊 Results

<!-- Paste the Summary and Comparisons tables from results/RESULTS.md. Never type numbers by hand. -->

| Experiment | Condition | Trials | Success | Partial | Fail | Success rate (95% CI) |
|---|---|---|---|---|---|---|
| quality | clean50 | 20 | | | | |
| quality | sloppy50 | 20 | | | | |

Every trial is scored with a fixed rubric from its video ([eval protocol](docs/eval_protocol.md)).
Full tables, including success by cube spot and failure modes: [results/RESULTS.md](results/RESULTS.md).
One training seed per model ([D7](docs/decisions.md)), so part of any gap may be seed variation.

## 🔧 What failed and how we fixed it

<!-- 3–5 sentences from docs/failure_analysis.md: the most common failure, what in the
demos caused it, what changed in the SOP, and the before/after numbers. -->

---

## 🎯 Task

Pick up a cube from one of 5 marked spots and drop it in a bowl.
**Success** = cube in the bowl **and** arm back home.

| | |
|---|---|
| Robot | SO-101 leader + follower arms (Feetech STS3215 servos) |
| Cameras | wrist + front, 640×480 at 30 fps |
| Scene | base, cameras and bowl taped down; spots S1–S5 marked; fixed lighting |
| Demos | recorded with a written [recording SOP](docs/SOP.md) |

## 🧰 Tech stack

| Layer | Tool | Why |
|---|---|---|
| Robot I/O, recording, training, rollout | LeRobot **v0.7.0** (`410c095e`), pinned in [D1](docs/decisions.md) | one version, so every dataset and checkpoint loads the same way |
| Policy | ACT (Action Chunking Transformer) | LeRobot default for low-cost arms |
| Data + models | Hugging Face Hub, org `MSZ-Robotics` | datasets and weights never go in git |
| Training compute | Google Colab / Kaggle GPU | Python 3.13 there, 3.12 locally ([D1](docs/decisions.md)) |
| Training curves | Trackio (local database copied off Colab) | v0.7.0 has no W&B option ([D2](docs/decisions.md)) |
| Scheduling + stats | [`eval/evaltool.py`](eval/evaltool.py), standard library only | Wilson 95% interval, Fisher exact test ([D6](docs/decisions.md)) |
| Wrappers | Bash scripts in [`scripts/`](scripts) | one place for ports, cameras and flags |
| Code quality | pre-commit: ruff, gitleaks, file hygiene | same checks locally and in CI |

## 🗂️ Folder structure

```text
so101-imitation-learning/
├── scripts/          # wrappers: teleop, record, train, eval + shared config.sh
│   └── check_rollout_args.py   # dry-run check of eval flags, no arm needed
├── eval/             # evaltool.py (schedule / report / demos) + its unit tests
├── results/          # trials.csv, recording_log.csv, RESULTS.md (generated)
├── docs/             # setup, SOP, eval protocol, decisions, status, handoff, ...
├── configs/          # train_config.json saved by each training run
├── calibration/      # calibration files for both arms
├── media/            # build photos, README GIF (no full videos)
├── .github/          # CI, PR template, CODEOWNERS
├── ARCHITECTURE.md   # how the pieces connect
├── CONTRIBUTIONS.md  # who did what (source for resumes and credit)
└── NOTES.md          # lab notebook, newest first
```

| Doc | What it is |
|---|---|
| [docs/setup.md](docs/setup.md) | Build, install, motor IDs, calibration, teleoperation |
| [docs/SOP.md](docs/SOP.md) | One-page recording procedure, including the sloppy-set protocol |
| [docs/eval_protocol.md](docs/eval_protocol.md) | Scoring rubric, trial schedule, experiments, statistics |
| [docs/failure_analysis.md](docs/failure_analysis.md) | Failure taxonomy and analysis |
| [docs/decisions.md](docs/decisions.md) | Every design and evaluation decision (D1, D2, ...) |
| [docs/plan.md](docs/plan.md) · [docs/STATUS.md](docs/STATUS.md) · [docs/handoff.md](docs/handoff.md) | Plan, weekly status, end-of-session handoff |
| [docs/model_card.md](docs/model_card.md) | Template for the Hugging Face model card |

---

## 🚀 Local setup

Full build and calibration walkthrough: [docs/setup.md](docs/setup.md). The short version:

**1. Install LeRobot v0.7.0 (outside this repo)**

```bash
conda create -y -n lerobot python=3.12
conda activate lerobot
conda install -y ffmpeg -c conda-forge
git clone https://github.com/huggingface/lerobot.git ~/lerobot
git -C ~/lerobot checkout v0.7.0
cd ~/lerobot && pip install -e ".[feetech]"
```

**2. Clone this repo and install the dev tools**

```bash
git clone https://github.com/MayureshMore/so101-imitation-learning.git
cd so101-imitation-learning
pip install -r requirements-dev.txt
pre-commit install
```

**3. Log in to Hugging Face** (write token; `.env.example` lists the variable names)

```bash
hf auth login
```

**4. Fill in your machine's settings once** — ports, camera indices, `HF_USER`

```bash
$EDITOR scripts/config.sh
```

**5. Check it works without an arm**

```bash
python -m unittest discover -s eval -v
CHECK_ONLY=1 scripts/eval.sh MSZ-Robotics/act_pipeline_test quality_clean50 5
```

> ⚠️ **Hardware:** label the leader and follower power supplies before plugging anything in
> (they may use different servo voltages). Motor commands run only with the arm's physical
> owner (ZP) present.

## ▶️ Reproduce

```bash
# Record (keys: → next episode, ← re-record, Esc stop)
scripts/record.sh so101_cube_to_bowl_clean 50 --dataset.no_stamp=true
scripts/record.sh so101_cube_to_bowl_sloppy 50 --dataset.no_stamp=true

# Train on a GPU (Colab/Kaggle)
scripts/train.sh so101_cube_to_bowl_clean act_clean50
scripts/train.sh so101_cube_to_bowl_sloppy act_sloppy50

# Evaluate: schedule, run block by block, score, report
python eval/evaltool.py schedule --experiment quality --conditions clean50 sloppy50 \
    --seed 1 --append results/trials.csv
scripts/eval.sh MSZ-Robotics/act_clean50 quality_clean50 5   # CHECK_ONLY=1 checks the flags with no arm
python eval/evaltool.py report results/trials.csv --out results/RESULTS.md
```

---

## 🔁 PR and commit workflow

```text
issue ──▶ branch <initials>/<type>/<desc> ──▶ commits (pre-commit runs) ──▶ PR ──▶ CI ──▶ review ──▶ rebase & merge
```

| Step | What happens | Enforced by |
|---|---|---|
| 1. Branch | `sp/fix/eval-rollout`, `mm/feat/...`; never commit to `main` | protected `main` |
| 2. Commit | Conventional Commits: `type(scope): summary` + `Refs: #N`; author = who did the work | team rules ([CLAUDE.md](CLAUDE.md) §4) |
| 3. Pre-commit | ruff lint + format, gitleaks, large-file and YAML checks, whitespace | [`.pre-commit-config.yaml`](.pre-commit-config.yaml) |
| 4. Open PR | what / why / how tested / results / checklist | [PR template](.github/pull_request_template.md) |
| 5. CI | pre-commit on all files, `unittest` for `eval/`, `bash -n` on every script | [`.github/workflows/ci.yml`](.github/workflows/ci.yml) |
| 6. Docs check | CI warns if code changed but `README.md` / `ARCHITECTURE.md` didn't | same CI, `docs-check` job |
| 7. Review | owner of the touched files is auto-requested; reviewer ≠ workstream owner | [CODEOWNERS](.github/CODEOWNERS) |
| 8. Merge | CI green + 1 human approval → "Rebase and merge" → delete branch | lead (ZP) |

Run the same checks CI runs, before you push:

```bash
pre-commit run --all-files
```

```bash
python -m unittest discover -s eval -v
```

## 👥 Who owns what

| Person | Workstream |
|---|---|
| Zeel Patel (ZP), lead | Arm build, calibration, recording SOP, recording demos |
| Mayuresh More (MM) | Training pipeline (ACT on Colab), statistical evaluation |
| Shradha Pujari (SP) | Trial protocol and rubric, scoring trials, failure analysis, generalization experiment |

Details per PR: [CONTRIBUTIONS.md](CONTRIBUTIONS.md).
