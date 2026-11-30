# SO-101 teleoperation and imitation learning

<!-- Replace with a 5–10 s GIF: the policy putting the cube in the bowl on its own. -->
![Policy running autonomously](media/gifs/demo.gif)

I teleoperated a low-cost 6-DOF SO-101 arm to record 50 pick-and-place demos, trained an
ACT policy with [LeRobot](https://github.com/huggingface/lerobot), and measured how demo
quality changes its success rate.

**Headline:** a policy trained on clean demos succeeded in **X/20** trials, and one trained on
deliberately sloppy demos succeeded in **X/20** (Fisher exact p = X).

| | Link |
|---|---|
| Clean dataset (50 episodes) | [hf.co/datasets/HF_USER/so101_cube_to_bowl_clean](https://huggingface.co/datasets/HF_USER/so101_cube_to_bowl_clean) |
| Sloppy dataset (50 episodes) | [hf.co/datasets/HF_USER/so101_cube_to_bowl_sloppy](https://huggingface.co/datasets/HF_USER/so101_cube_to_bowl_sloppy) |
| Trained ACT model | [hf.co/HF_USER/act_clean50](https://huggingface.co/HF_USER/act_clean50) |
| Video (60–90 s) | _link_ |
| Training curves | _W&B link_ |

## Results

<!-- Paste the Summary and Comparisons tables from results/RESULTS.md. -->

| Experiment | Condition | Trials | Success | Partial | Fail | Success rate (95% CI) |
|---|---|---|---|---|---|---|
| quality | clean50 | 20 | | | | |
| quality | sloppy50 | 20 | | | | |

Every trial was scored with a fixed rubric from its video. See [eval protocol](docs/eval_protocol.md).
The full tables, including success by cube spot and failure modes, are in
[results/RESULTS.md](results/RESULTS.md).

## What failed and how I fixed it

<!-- 3–5 sentences from docs/failure_analysis.md: the most common failure, what in the
demos caused it, what you changed in the SOP, and the before/after numbers. -->

## Task

Pick up a cube from one of 5 marked spots and drop it in a bowl. **Success** means the cube
ends up in the bowl and the arm returns home.

- **Robot:** SO-101 leader + follower arms (Feetech STS3215 servos)
- **Cameras:** wrist camera + front camera, 640×480 at 30 fps
- **Scene:** arm base, cameras and bowl taped down. Cube spots S1–S5 marked. Fixed lighting.
- **Demos:** recorded with a written [recording SOP](docs/SOP.md)

## Reproduce

```bash
# 1. Set ports, camera indices and your HF username once
$EDITOR scripts/config.sh

# 2. Record (keys: → next episode, ← re-record, Esc stop)
scripts/record.sh so101_cube_to_bowl_clean 50
scripts/record.sh so101_cube_to_bowl_sloppy 50

# 3. Train on a GPU (Colab/Kaggle)
scripts/train.sh so101_cube_to_bowl_clean act_clean50
scripts/train.sh so101_cube_to_bowl_sloppy act_sloppy50

# 4. Evaluate: schedule trials, run them block by block, score, report
python eval/evaltool.py schedule --experiment quality --conditions clean50 sloppy50 \
    --seed 1 --append results/trials.csv
scripts/eval.sh HF_USER/act_clean50 act_clean50 5
python eval/evaltool.py report results/trials.csv --out results/RESULTS.md
```

Build and calibration steps are in [docs/setup.md](docs/setup.md).
LeRobot version used: `X` (commit `X`).

## Repo layout

| Path | What it is |
|---|---|
| [docs/setup.md](docs/setup.md) | Build, install, motor IDs, calibration, teleoperation |
| [docs/SOP.md](docs/SOP.md) | One-page recording procedure, including the sloppy-set protocol |
| [docs/eval_protocol.md](docs/eval_protocol.md) | Scoring rubric, trial schedule, experiments, statistics |
| [docs/failure_analysis.md](docs/failure_analysis.md) | Failure taxonomy and analysis |
| [docs/model_card.md](docs/model_card.md) | Template for the Hugging Face model card |
| [scripts/](scripts) | Wrappers around `lerobot-teleoperate`, `lerobot-record` and `lerobot-train` |
| [eval/evaltool.py](eval/evaltool.py) | Schedules trials, scores them, writes the results tables (stdlib only) |
| [results/](results) | `trials.csv` (one row per trial), `recording_log.csv` (one row per demo), `RESULTS.md` |
| [configs/](configs) | The `train_config.json` saved by each training run |
| [calibration/](calibration) | Calibration files for both arms |
| [NOTES.md](NOTES.md) | Lab notebook: issues, fixes and decisions, by date |
