# Creative agents | Review and recovery

[![Review tests](https://github.com/dave-a-ctrl/Creative-Agents/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/dave-a-ctrl/Creative-Agents/actions/workflows/checks.yml)

I used Codex and Claude to build a multi-agent workflow for design and publishing. The coordinator retries failed steps. I review designs before publication. This repository demonstrates that process with simulated agents.

[Portfolio](https://github.com/dave-a-ctrl/dave-a-ctrl) · [Local coordinator](coordinator.py) · [Tests](test_coordinator.py)

## An automotive render review

[Why I held back the final render](render-review.md) follows two independent visual reviews and a file check running in parallel. One reviewer scored the new image **11 points below** the production estimate. The key issue was how the depth of field changed the perceived scale of the car.

## My contribution

I set the handoff between automated layout and my review of a design. The demo uses a copper coupe study to show how a failed layout can be retried while keeping the original design. I review the exact preview before approving delivery.

~~~mermaid
flowchart LR
    A[Design agent] --> B[Layout agent]
    B -->|Timeout| C{Attempts left?}
    C -->|Yes| B
    C -->|No| D[Stop]
    B -->|Preview| E{My review}
    E -->|Revise| A
    E -->|Approve| F[Local handoff]
~~~

## What happens when layout fails?

The coordinator keeps the completed design and retries layout alone. In the example below, the first layout attempt times out. The second produces a preview and the workflow pauses.

~~~text
design / 1 / ready
layout / 1 / timeout
layout / 2 / ready
awaiting review
~~~

## Try the local reconstruction

This small Python simulation uses deterministic stand-ins for the agents. It makes no model calls and never publishes to an external service. The retry limit and revision checks are demonstration choices.

1. Run `python coordinator.py prepare` with Python 3.9 or later.
2. Read `output/preview.md` and copy the SHA-256 revision printed by the coordinator.
3. Replace REVISION below with the full hash and choose one action.

~~~sh
python coordinator.py approve --revision REVISION
python coordinator.py reject --revision REVISION
~~~

Approval writes a local copy named after the reviewed revision. Rejection closes that review. Run prepare again with a revised brief. Editing a preview after preparation invalidates the approval check. The hash identifies content and does not authenticate the reviewer.

## Exercise recovery

~~~sh
python coordinator.py prepare --failures 3
python -m unittest -v
~~~

The first command intentionally raises TimeoutError after three attempts. Other errors stop immediately. The tests cover recovery, retry exhaustion, permanent errors, modified drafts, rejection and approval. Run one review at a time in this single-user demo.


## Usage rights

The [MIT license](LICENSE) covers my Python code, tests and original code examples. Documentation, artwork, images and video are excluded from the code license. All rights reserved where applicable. Third-party components retain their own licenses.
