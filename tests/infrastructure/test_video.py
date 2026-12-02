import numpy as np

from penalty_scout.infrastructure.video import VideoWriter, read_frames


def test_frames_survive_a_write_and_read_round_trip(tmp_path):
    output = tmp_path / "clip.mp4"

    with VideoWriter(output, fps=10) as writer:
        for _ in range(5):
            writer.write(np.zeros((64, 64, 3), dtype=np.uint8))

    frames = list(read_frames(output))

    assert len(frames) == 5
    assert frames[0].shape == (64, 64, 3)