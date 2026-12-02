# Glossary

The shared vocabulary of this project. Code, docs and charts use these terms
with exactly these meanings.

## Sides

**Goal sides** are always from the **kicker's point of view**: `LEFT` is the
post on the kicker's left. This applies to the shot placement _and_ to the
goalkeeper's dive, so `dive == placement.horizontal` reads as "the keeper
guessed the side".

**Body sides** are **anatomical**: `LEFT_ANKLE` is the person's own left ankle,
regardless of where they face. Goal sides and body sides are different concepts.

## Coordinates

**Goal coordinates** are normalized to the goal frame: `x=0` is the kicker's
left post, `x=1` the right post, `y=0` the ground, `y=1` the crossbar. Values
outside 0–1 mean the ball missed the target; `y < 0` is impossible.

**Image coordinates** are normalized to the frame: `x=0` is the left edge,
`y=0` the **top** edge. In images, y grows downward.

## Terms

| Term          | Meaning                                                                   |
| ------------- | ------------------------------------------------------------------------- |
| **Kicker**    | The player taking the penalty. Not "striker", which is a position         |
| **Placement** | Which of the 9 goal zones the ball crossed, plus whether it was on target |
| **Outcome**   | What happened: goal, saved, woodwork or off target                        |
| **Dive**      | The side the goalkeeper committed to, in goal sides                       |
| **Scene**     | The kicker and the goalkeeper identified within one frame                 |
| **Keypoint**  | One body point with a position and a confidence from 0 to 1               |
| **Visible**   | A keypoint whose confidence is at or above 0.5                            |
| **On target** | The ball crossed the line within the goal frame                           |
