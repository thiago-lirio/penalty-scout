# 4. Documentation lives in the repository, not in the GitHub wiki

**Status:** accepted

## Context

Design decisions and vocabulary need a home. GitHub offers a wiki, stored in a
separate repository, and plain files inside this one.

## Decision

Documentation lives in `docs/` and is committed alongside the code it describes.

## Consequences

- A change in behaviour and the document explaining it land in the same commit,
  so the docs cannot silently describe a version that no longer exists.
- Documentation is reviewed in the same pull request as the code.
- Cost: no wiki navigation or search. Acceptable for a project with no user
  community to write tutorials for.
