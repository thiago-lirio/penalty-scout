import cv2
import numpy as np

from penalty_scout.domain.penalty_scene import PenaltyScene
from penalty_scout.domain.pose import SKELETON, BodyPart, PersonPose

# OpenCV uses BGR, not RGB
KICKER_COLOR = (80, 220, 80)    # green
KEEPER_COLOR = (0, 165, 255)    # orange

def draw_scene(frame: np.ndarray, scene: PenaltyScene) -> np.ndarray:
    """Return a copy of the frame with both skeletons drawn on it."""
    annotated = frame.copy()
    _draw_pose(annotated, scene.kicker, KICKER_COLOR, "KICKER")
    _draw_pose(annotated, scene.goalkeeper, KEEPER_COLOR, "KEEPER")
    return annotated

def _draw_pose(
    image: np.ndarray, pose: PersonPose, color: tuple[int, int, int], label: str
) -> None:
    height, width = image.shape[:2]

    def to_pixels(part: BodyPart) -> tuple[int, int] | None:
        keypoint = pose.visible(part)
        if keypoint is None:
            return None
        return int(keypoint.x * width), int(keypoint.y * height)

    for first, second in SKELETON:
        start, end = to_pixels(first), to_pixels(second)
        if start and end:
            cv2.line(image, start, end, color, thickness=2)

    for part in BodyPart:
        point = to_pixels(part)
        if point:
            cv2.circle(image, point, radius=3, color=color, thickness=-1)

    anchor = to_pixels(BodyPart.NOSE) or to_pixels(BodyPart.LEFT_HIP)
    if anchor:
        x, y = anchor
        cv2.putText(
            image, label, (x - 30, y - 20),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, thickness=2,
        )

