# 2. Shot placement as a 3x3 grid, separate from outcome

**Status:** accepted

## Context

Analysis needs more than left/center/right: height matters, and shots that miss
still carry information about which side the kicker favours.

## Decision

Placement is two independent dimensions (horizontal and vertical thirds), giving
9 zones. Coordinates outside 0–1 are allowed and keep their side, so a shot wide
left is still `LEFT`. Whether the ball went in is an `Outcome`, not a position.

## Consequences

- Off-target shots are analyzed with the same code as on-target ones, with no special cases.
- Woodwork is an outcome, so a ball measured slightly inside or outside the post
  is accepted, since detection is imprecise exactly at the line.
- `y < 0` is rejected as physically impossible, which guards against detector noise.
