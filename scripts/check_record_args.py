"""Check lerobot-record arguments without an arm.

`CHECK_ONLY=1 scripts/record.sh ...` runs this with the exact flags it would pass to
lerobot-record. It parses them with the same parser lerobot-record uses, then stops before
connecting to anything: no port is opened, no camera is read and no dataset folder is
created. Running lerobot-record itself with fake ports could leave a local dataset folder
behind, and with `--dataset.no_stamp=true` that folder would then block the real recording.

`cfg.robot.type` prints as `so100_follower`. That's expected: in v0.7.0 one config class is
registered under both the SO-100 and SO-101 names.

Needs LeRobot v0.7.0 installed (decision D1).
"""

# No `from __future__ import annotations` here: LeRobot's parser reads the type hint of
# check()'s argument at run time, and that import would turn it into a plain string.
import copy

from lerobot.configs import parser
from lerobot.scripts.lerobot_record import RecordConfig
from lerobot.utils.import_utils import register_third_party_plugins


@parser.wrap()
def check(cfg: RecordConfig) -> None:
    ds = cfg.dataset
    # What the dataset will be called on the Hub. stamp_repo_id() is what lerobot-record
    # calls when it creates a new dataset; it does nothing when no_stamp is set.
    final = copy.deepcopy(ds)
    if not cfg.resume:
        final.stamp_repo_id()
    cameras = ", ".join(f"{k}={v.index_or_path}" for k, v in cfg.robot.cameras.items())
    rows = [
        ("robot", f"{cfg.robot.type} id={cfg.robot.id} port={cfg.robot.port}"),
        ("teleop", f"{cfg.teleop.type} id={cfg.teleop.id} port={cfg.teleop.port}"),
        ("cameras", cameras or "none"),
        ("dataset", ds.repo_id),
        ("no_stamp", ds.no_stamp),
        ("name on the Hub", final.repo_id),
        ("resume", cfg.resume),
        ("episodes", ds.num_episodes),
        ("task", ds.single_task),
        ("episode time (s)", ds.episode_time_s),
        ("reset time (s)", ds.reset_time_s),
        ("fps", ds.fps),
        ("push to Hub", ds.push_to_hub),
    ]
    width = max(len(name) for name, _ in rows)
    print("lerobot-record arguments are valid:")
    for name, value in rows:
        print(f"  {name:<{width}}  {value}")
    if final.repo_id != ds.repo_id:
        raise SystemExit(f"dataset name would change to {final.repo_id}; pass --dataset.no_stamp=true")


if __name__ == "__main__":
    register_third_party_plugins()
    check()
