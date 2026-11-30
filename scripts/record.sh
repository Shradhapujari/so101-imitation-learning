#!/usr/bin/env bash
# Record teleoperated demos into <HF_USER>/<dataset_name> and push them to the Hub.
#
# Usage: scripts/record.sh <dataset_name> <num_episodes> [extra lerobot-record flags]
#   scripts/record.sh so101_cube_to_bowl_clean 50
#   scripts/record.sh so101_cube_to_bowl_sloppy 50
#   scripts/record.sh so101_cube_to_bowl_clean 20 --resume=true   # add to an existing dataset
#
# Keys while recording:  →  end the episode early   ←  re-record it   Esc  stop and save
#
# --dataset.no_stamp=true keeps the name exactly as given. Without it, LeRobot 0.7 appends a
# date-time tag to every new dataset, which breaks --resume=true and the names train.sh expects.
#
# CHECK_ONLY=1 parses every flag exactly as lerobot-record would, then stops before opening a
# port or creating a dataset folder. Use it to check the flags with no arm connected.
# It uses `python` from PATH; set PYTHON to use another interpreter.
set -euo pipefail
here="$(dirname "$0")"
source "$here/config.sh"
require HF_USER FOLLOWER_PORT LEADER_PORT

name="${1:?dataset name, e.g. so101_cube_to_bowl_clean}"
episodes="${2:?number of episodes, e.g. 50}"
shift 2

args=(
  --robot.type=so101_follower
  --robot.port="$FOLLOWER_PORT"
  --robot.id="$FOLLOWER_ID"
  --robot.cameras="$CAMERAS"
  --teleop.type=so101_leader
  --teleop.port="$LEADER_PORT"
  --teleop.id="$LEADER_ID"
  --display_data=true
  --dataset.repo_id="$HF_USER/$name"
  --dataset.no_stamp=true
  --dataset.num_episodes="$episodes"
  --dataset.single_task="$TASK"
  --dataset.episode_time_s="$EPISODE_TIME_S"
  --dataset.reset_time_s="$RESET_TIME_S"
)

if [[ "${CHECK_ONLY:-0}" == 1 ]]; then
  run "${PYTHON:-python}" "$here/check_record_args.py" "${args[@]}" "$@"
else
  run lerobot-record "${args[@]}" "$@"
fi
