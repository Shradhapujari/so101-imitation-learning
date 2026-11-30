# Recording SOP: cube to bowl (SO-101)

**Version:** v1 · **Owner:** Zeel · **Applies to:** `so101_cube_to_bowl_clean` and `so101_cube_to_bowl_sloppy`

Fill in every `__` before your first recording session. Measure these values; don't guess them.
If you change any rule, raise the version number and write down why in [NOTES.md](../NOTES.md).
The policy only learns what the demos show, so this page decides what the policy does.

## 1. Task and success test

**Task string:** `Put the cube in the bowl` (use this exact text for every episode)

A demo **succeeds** when the cube is resting inside the bowl, the arm is back in the home
pose, and the arm stays still for about 1 s before the episode ends.

## 2. Scene (check before every session)

- [ ] Arm base taped at its marks. Front camera taped at its mark; the wrist camera mount is tight.
- [ ] Bowl inside its taped outline, __ mm from the base.
- [ ] Cube spots **S1–S5** marked with tape. Each is __ mm from the base (see `media/scene_top.jpg`).
- [ ] Lighting: __ (for example, ceiling light on, blinds closed, desk lamp off). No direct sun.
- [ ] Nothing else on the table. Nothing in the front camera's view except the arm, cube and bowl.
- [ ] Power bricks checked against their labels (leader __ V, follower __ V).

## 3. Pre-session checks (5 minutes)

1. Run `lerobot-find-cameras opencv`. Confirm the wrist and front camera indices match `scripts/config.sh`.
2. Teleoperate for 30 s with `scripts/teleop.sh`. The follower should track smoothly with no jitter.
3. Do one practice pick at each spot. Do not record these.
4. Write the date, time, lighting and any changes in the session log.

## 4. Episode protocol

| Phase | Rule |
|---|---|
| Start | The arm is in the **home pose** (photo: `media/home_pose.jpg`) with the gripper open. Wait for the recording cue. |
| Reach | Move in one smooth path to above the cube. Always approach **from above**, with the gripper turned the same way every time (__°). |
| Grasp | Go down, then close the gripper **once**. Grab the cube across two flat faces, near its middle. |
| Lift | Lift straight up about __ cm before moving sideways. |
| Transport | Move in one smooth arc to above the bowl centre. Do not stop along the way. |
| Release | Open the gripper when the cube is about __ cm above the bowl. |
| Return | Move back to the home pose and hold still for about 1 s. Then end the episode with **→**. |

- **Speed:** steady and medium. Each episode should take about __ s (aim for 8–15 s). Same speed every episode.
- **Operator hand:** keep your hand and the leader arm out of the front camera's view.
- **Spot order:** cycle S1 → S2 → S3 → S4 → S5 and repeat. 50 episodes means 10 per spot.
- **Cube placement:** centre the cube on the spot mark, with its faces lined up with the tape edges.
- **Breaks:** take a 5-minute break every 10 episodes. Tired operators make sloppy demos.

## 5. When to re-record an episode

Press **←** (re-record) right away if any of these happen:

- The gripper closes more than once (a re-grasp).
- You stop for more than about 0.5 s during reach or transport.
- The cube is knocked, slides, or is dropped.
- The arm hits the bowl, the table or itself.
- The cube or gripper leaves either camera's view, or your hand covers the front camera.
- The arm does not return home before the time limit.
- The cube was on the wrong spot.

Mark the re-recorded attempt in the session log as `redo` and give the reason. How often you
re-record, and why, is useful data in itself.

## 6. Session log

Add one row per attempt to [results/recording_log.csv](../results/recording_log.csv):
`dataset, episode, spot, kept, flaws, duration_s, notes`.

- Kept episode: `kept=yes`, plus its episode index (LeRobot starts counting at 0).
- Re-recorded attempt: `kept=redo`, leave `episode` blank, and put the reason in `notes` (for example, `regrasp`).

`python eval/evaltool.py demos results/recording_log.csv` checks that the spots are covered
evenly and counts the reasons you re-recorded.

## 7. Sloppy set (deliberate, controlled)

Record the sloppy set with the same scene, spots and spot order. Only the operator's
behaviour changes. In every sloppy episode, include **at least one** of these flaws, and tag
each flaw you used in the `flaws` column (separate several tags with `;`):

| Tag | What to do |
|---|---|
| `hesitation` | Pause for 1–2 s during the reach or the transport. |
| `regrasp` | Close the gripper, open it, then grasp again. |
| `uneven_speed` | Move fast for one half of the episode and slow for the other half. |
| `approach_angle` | Approach the cube from the side or at a different wrist angle. |
| `path_detour` | Take a curved or indirect path to the bowl. |

Spread the flaws across the set: about 10 episodes for each tag, mixed across spots. If one
spot gets all the hesitations, you cannot tell whether a failure at that spot comes from the
spot or from the hesitations.

## 8. Spotting a bad demo while you record

Watch the live view (`--display_data=true`). Re-record if you see:
- The gripper value change more than twice in one episode.
- A flat stretch in the joint plots during reach or transport (you stopped).
- The cube not centred between the gripper fingers in the wrist view.
- An episode much shorter or longer than your usual time.
