import numpy as np

from penalty_scout.application.annotate_clip import annotate_clip
from penalty_scout.domain.pose import BodyPart, Keypoint, PersonPose

def pose_at(y: float) -> PersonPose:
  return PersonPose({part: Keypoint(0.5, y, 0.9) for part in BodyPart})

class FakePoseEstimator:
  """A PoseEstimator that returns scripted poses, one list per frame."""

  def __init__(self, poses_per_frame: list[list[PersonPose]]):
    self._poses_per_frame = list(poses_per_frame)

  def estimate(self, frame: np.ndarray) -> list[PersonPose]:
    return self._poses_per_frame.pop(0)

def blank_frame() -> np.ndarray:
  return np.zeros((100, 200, 3), dtype=np.uint8)

def test_every_frame_is_returned_with_its_scene():
    frames = [blank_frame(), blank_frame()]
    estimator = FakePoseEstimator([[pose_at(0.2), pose_at(0.9)]] * 2)

    annotated = list(annotate_clip(frames, estimator))

    assert len(annotated) == 2
    assert all(item.recognized for item in annotated)

def test_unrecognized_frames_are_kept_without_a_scene():
    frames = [blank_frame(), blank_frame()]
    estimator = FakePoseEstimator([[pose_at(0.5)], [pose_at(0.2), pose_at(0.9)]])

    first, second = list(annotate_clip(frames, estimator))

    assert first.scene is None
    assert not first.recognized
    assert second.recognized


def test_frames_are_processed_lazily():
    estimator = FakePoseEstimator([[pose_at(0.2), pose_at(0.9)]])

    stream = annotate_clip([blank_frame(), blank_frame()], estimator)
    next(stream)  # only the first frame is consumed, so only one script entry is used