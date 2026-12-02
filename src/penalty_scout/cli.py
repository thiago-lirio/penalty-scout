import argparse
from pathlib import Path

from penalty_scout.application.annotate_clip import annotate_clip
from penalty_scout.infrastructure.rendering import draw_scene
from penalty_scout.infrastructure.video import VideoWriter, read_fps, read_frames
from penalty_scout.infrastructure.yolo_pose_estimator import YoloPoseEstimator


def main() -> None:
    parser = argparse.ArgumentParser(description="Annotate a penalty clip with poses.")
    parser.add_argument("clip", type=Path, help="input video file")
    parser.add_argument("-o", "--output", type=Path, default=Path("annotated.mp4"))
    args = parser.parse_args()

    estimator = YoloPoseEstimator()
    recognized = 0
    total = 0

    with VideoWriter(args.output, fps=read_fps(args.clip)) as writer:
        for item in annotate_clip(read_frames(args.clip), estimator):
            total += 1
            frame = item.frame
            if item.scene is not None:
                recognized += 1
                frame = draw_scene(frame, item.scene)
            writer.write(frame)

    print(f"Scene recognized in {recognized}/{total} frames -> {args.output}")


if __name__ == "__main__":
    main()