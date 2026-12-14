# Creative agents | Review and recovery

[![Review tests](https://github.com/dave-a-ctrl/Creative-Agents/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/dave-a-ctrl/Creative-Agents/actions/workflows/checks.yml)

I used Codex and Claude to build a design and publishing workflow. I review the artwork before it goes on sale. The production process below runs in StarNet. The [local exercise](#try-the-local-reconstruction) simulates a layout failure and approval offline.

[Portfolio](https://github.com/dave-a-ctrl/dave-a-ctrl) · [Local coordinator](coordinator.py) · [Tests](test_coordinator.py)

## Four agents and one shared queue

The agents run on separate schedules. Each reads the shared queue and picks up eligible work. The arrows show how an item changes state. My approval is a separate check, so a finished design can wait safely between runs.

~~~mermaid
flowchart TD
    S[Scout · Research] -->|new| I[Ink · Design and quality review]
    I -->|upload_pending| U[Keep the finished artwork]
    U -->|Retry upload next run| I
    I -->|dropped| D[Stop]
    I -->|design_ready| R{My visual review}
    R -->|Wait or reject| H[Hold publication]
    R -->|Approve| M[Maker · Printify and Etsy]
    M -->|failed| F[Record reason and investigate]
    M -->|live| P[Hype · TikTok and Pinterest]
    P --> L[Posting history]
~~~

| Agent | Decision or handoff |
|---|---|
| Scout | Research product ideas and add candidates to the queue. |
| Ink | Check anatomy and collection style, choose printing or embroidery, and submit a preview. A failed transfer can reuse the artwork. |
| Maker | Check my approval, prepare product variants and verify the listing. A failed listing stays out of promotion. |
| Hype | Choose from live listings and consult the posting history before scheduling social content. |

### Recovery example · Embroidery placement

A design intended for the left chest kept appearing in the center. Retrying publication reused an older draft with the wrong placement. Three isolated draft tests confirmed the provider supported left-chest placement. The draft lookup was corrected and the resulting mockups were checked.

On December 2, 2026, the production log recorded **four approved designs live**. That is a count of designs in this run. One design can appear on several products. The control that mattered here was checking placement on the mockup before accepting the result.

This summary draws on the role specifications and a production log. Prompts, customer data, queue records and service connections stay private. The demo below has its own retry limit and uses a preview hash to illustrate approval of a specific revision.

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
