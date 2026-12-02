from collections.abc import Iterator
from pathlib import Path

import cv2
import numpy as np

DEFAULT_FPS = 25.0


def read_frames(path: Path | str) -> Iterator[np.ndarray]:
    """Yield the frames of a video one at a time, never loading the whole clip."""
    capture = cv2.VideoCapture(str(path))
    if not capture.isOpened():
        raise FileNotFoundError(f"Could not open video: {path}")
    try:
        while True:
            success, frame = capture.read()
            if not success:
                return
            yield frame
    finally:
        capture.release()


def read_fps(path: Path | str) -> float:
    capture = cv2.VideoCapture(str(path))
    try:
        fps = capture.get(cv2.CAP_PROP_FPS)
    finally:
        capture.release()
    return fps if fps > 0 else DEFAULT_FPS


class VideoWriter:
    """Writes frames to an .mp4 file, sizing the output from the first frame."""

    def __init__(self, path: Path | str, fps: float = DEFAULT_FPS) -> None:
        self._path = str(path)
        self._fps = fps
        self._writer: cv2.VideoWriter | None = None

    def write(self, frame: np.ndarray) -> None:
        if self._writer is None:
            height, width = frame.shape[:2]
            codec = cv2.VideoWriter_fourcc(*"mp4v")
            self._writer = cv2.VideoWriter(self._path, codec, self._fps, (width, height))
        self._writer.write(frame)

    def close(self) -> None:
        if self._writer is not None:
            self._writer.release()
            self._writer = None

    def __enter__(self) -> "VideoWriter":
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()