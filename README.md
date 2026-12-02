# Penalty Scout

A computer vision tool that analyzes penalty kicks from broadcast video
to reveal kicker and goalkeeper tendencies.

## The question

Can a kicker's body posture before contact predict the shot direction?
And how early do goalkeepers commit to a side?

## Status

Work in progress — the video pipeline and the domain model are in place.

## How it works

1. A pose model finds every person in the frame and their 17 body keypoints.
2. The domain decides which of those people are the kicker and the goalkeeper.
3. Each kick is recorded as placement (a 3x3 goal grid), keeper dive and outcome.
4. The analysis turns a set of kicks into a scouting report.

## Usage

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows
pip install -e ".[dev]"

python -m penalty_scout.cli data/raw/clip.mp4 -o data/output/annotated.mp4
```

The command prints how many frames a penalty scene was recognized in, and
writes a copy of the clip with both skeletons drawn on it.

## Architecture

The project follows ports and adapters, so the football rules never depend
on which pose model is plugged in.

```
src/penalty_scout/
├── domain/
│   ├── shot_placement.py     where the ball crossed the line (3x3 grid)
│   ├── penalty_kick.py       the kick entity and its invariants
│   ├── pose.py               body parts, keypoints and the skeleton
│   └── penalty_scene.py      who is the kicker, who is the goalkeeper
├── application/
│   ├── ports.py              the PoseEstimator contract
│   └── annotate_clip.py      use case: find the scene in every frame
├── infrastructure/
│   ├── yolo_pose_estimator.py  the YOLO adapter
│   ├── rendering.py            drawing skeletons with OpenCV
│   └── video.py                reading and writing video files
└── cli.py                    composition root: wires everything together
```

Design decisions are recorded in [docs/adr/](docs/adr/).
The shared vocabulary is defined in [docs/glossary.md](docs/glossary.md).

## Tests

```bash
pytest -m "not integration"     # fast unit tests
pytest                          # everything, including real model tests
```

## Scope and limitations

- Tuned for the behind-the-kicker camera angle. Side angles break the
  kicker/goalkeeper identification (see ADR 0003).
- The pose model is trained on COCO, a general-purpose dataset, not on football
  footage. Accuracy on occluded or distant players is not yet measured.
- Video clips are used for research only and are not redistributed.

## Roadmap

- [x] Model shot placement as a 3x3 goal grid
- [x] Model the penalty kick entity with its invariants
- [x] Estimate body pose through a swappable port
- [x] Identify kicker and goalkeeper in a frame
- [x] Process full clips and render annotated output
- [ ] Detect the contact frame and the goalkeeper's reaction time
- [ ] Build a labeled penalty dataset
- [ ] Analyze kicker tendencies
- [ ] Generate a scouting report per kicker
