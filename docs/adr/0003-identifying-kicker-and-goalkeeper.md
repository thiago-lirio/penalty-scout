# 3. Identifying the kicker and the goalkeeper by hip height

**Status:** accepted

## Context

A frame contains the kicker, the goalkeeper, the referee and other players. The
system must tell them apart before any analysis.

## Decision

From behind the kicker, the person whose hips sit lowest in the image is the
kicker, and the highest is the goalkeeper. Hips are used because they are the
most stable body reference: unlike the head they do not bob while running, and
unlike the ankles they are rarely cropped. Poses without visible hips are
discarded, and fewer than two valid people raises `SceneNotRecognizedError`.

## Consequences

- Works only for the behind-the-kicker angle. Side angles would need a different
  rule, likely based on distance to the ball or the goal.
- The system refuses to guess rather than producing a wrong scene, which keeps
  bad data out of the analysis.
