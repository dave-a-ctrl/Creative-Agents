# Why I held back the final render

An automotive preview looked better after a change to the clear coat. The production agent scored the new version **65/100**. A separate reviewer gave it **54/100**. I kept the scene in review before committing to a 2,048-sample final render.

## What each agent could see

In this December 2026 run, Claude dispatched three read-only tasks in parallel. Each visual reviewer received the same brief and two reference images, plus one candidate. Neither saw the other candidate, the production notes or the previous scores.

| Task | Result | Duration |
|---|---|---:|
| Review A | 55/100 | 50 s |
| Review B | 54/100 | 58 s |
| Check files | 20 renders at 1942 × 809, five contact sheets and 18 crops checked for empty files | 19 s |

The whole review took about 80 seconds including coordination. The file check found no empty files. It could not tell whether the vehicle looked convincing.

## What changed the decision

For a discrepancy over five points, the independent score took precedence. Version B missed the production estimate by eleven. The reviewers saw improvements in the finish, palette and vanishing point, but the shallow depth of field at f/1.4 made a full-size car look like a miniature.

The useful finding was the scale problem. A one-point difference between two separate reviewers is too little evidence to rank the images. The next check was to revisit depth of field at preview quality before spending more render time.

## What you can reproduce

This is an anonymized account of a single run. The source frames, internal reports and production scripts remain private. The [local exercise](README.md#try-the-local-reconstruction) demonstrates retries and human approval using simulated agents. It does not evaluate these renders or connect to a publisher.
