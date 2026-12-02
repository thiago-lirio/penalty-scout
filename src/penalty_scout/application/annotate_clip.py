from collections.abc import Iterable, Iterator
from dataclasses import dataclass

import numpy as np

from penalty_scout.application.ports import PoseEstimator
from penalty_scout.domain.penalty_scene import PenaltyScene, SceneNotRecognizedError

@dataclass(frozen=True, eq=False)
class AnnotatedFrame:
  """A video frame together with the penalty scene found in it, if any."""

  frame: np.ndarray
  scene: PenaltyScene | None

  @property
  def recognized(self) -> bool:
    return self.scene is not None

def annotate_clip(
  frames: Iterable[np.ndarray], estimator: PoseEstimator
) -> Iterator[AnnotatedFrame]:
  """Find the kicker and the goalkeeper in every frame of a clip.

    Frames where no scene can be recognized are yielded with scene=None
    instead of being dropped, so the output stays aligned with the input.
  """
  for frame in frames:
    try:
      scene = PenaltyScene.from_poses(estimator.estimate(frame))
    except SceneNotRecognizedError:
      scene = None
    yield AnnotatedFrame(frame, scene)
