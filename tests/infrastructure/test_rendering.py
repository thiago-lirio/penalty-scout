import numpy as np

from penalty_scout.domain.penalty_scene import PenaltyScene
from penalty_scout.domain.pose import BodyPart, Keypoint, PersonPose
from penalty_scout.infrastructure.rendering import KEEPER_COLOR, KICKER_COLOR, draw_scene


def pose_at(y: float) -> PersonPose:
    return PersonPose({part: Keypoint(0.5, y, 0.9) for part in BodyPart})


def scene() -> PenaltyScene:
    return PenaltyScene.from_poses([pose_at(0.2), pose_at(0.8)])


def test_drawing_does_not_touch_the_original_frame():
    frame = np.zeros((200, 200, 3), dtype=np.uint8)

    draw_scene(frame, scene())

    assert frame.sum() == 0


def test_kicker_and_goalkeeper_are_drawn_in_their_own_colors():
    frame = np.zeros((200, 200, 3), dtype=np.uint8)

    annotated = draw_scene(frame, scene())

    colors = {tuple(pixel) for row in annotated for pixel in row}
    assert KICKER_COLOR in colors
    assert KEEPER_COLOR in colors