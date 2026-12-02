# 1. Ports and adapters for the pose model

**Status:** accepted

## Context

The analysis needs body keypoints from a pose model. Calling the model directly
from the business logic would make every test load a real neural network, mix
tensor handling with football rules, and make swapping models a rewrite.

## Decision

The application declares a `PoseEstimator` port (a `Protocol`). The YOLO model
is an adapter in `infrastructure/`. Business logic receives the estimator as an
argument instead of creating one.

## Consequences

- Unit tests use a fake estimator and run in milliseconds with fully controlled scenarios.
- Swapping YOLO for another model touches one file.
- Cost: one extra layer of indirection, which is only justified because the
  dependency is both slow to test and likely to change.
