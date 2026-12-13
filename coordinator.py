"""Local simulation. Design and publishing agents are deterministic stand-ins."""
import argparse
import hashlib
import json
from pathlib import Path


def design_agent(brief):
    return f"# {brief.strip()}\n\nStudio study · Soft light on copper.\n"


def publishing_agent(draft, attempt, failures):
    if attempt <= failures:
        raise TimeoutError("Simulated layout timeout")
    return "Portfolio preview\n\n" + draft


def retry(step, action, log, limit=3):
    for attempt in range(1, limit + 1):
        try:
            result = action(attempt)
        except TimeoutError:
            log.append(f"{step} / {attempt} / timeout")
            if attempt == limit:
                raise
        else:
            log.append(f"{step} / {attempt} / ready")
            return result


def digest(data):
    return hashlib.sha256(data).hexdigest()


def prepare(folder, brief, failures=1):
    folder.mkdir(parents=True, exist_ok=True)
    state = folder / "review.json"
    state.unlink(missing_ok=True)
    events = []
    draft = retry("design", lambda _: design_agent(brief), events)
    preview = retry("layout", lambda n: publishing_agent(draft, n, failures), events)
    data = preview.encode("utf-8")
    (folder / "preview.md").write_bytes(data)
    record = {"sha256": digest(data), "events": events, "status": "awaiting review"}
    state.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return record


def decide(folder, decision, revision):
    state = folder / "review.json"
    record = json.loads(state.read_text(encoding="utf-8"))
    data = (folder / "preview.md").read_bytes()
    if record["status"] != "awaiting review":
        raise ValueError("This review is closed")
    if revision != record["sha256"] or digest(data) != revision:
        raise ValueError("Preview changed. Prepare and review a new revision.")
    if decision == "approve":
        (folder / f"approved-{revision}.md").write_bytes(data)
        record["status"] = "approved locally"
    elif decision == "reject":
        record["status"] = "changes requested"
    else:
        raise ValueError("Expected approve or reject")
    state.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "approve", "reject"])
    parser.add_argument("--brief", default="Copper coupe")
    parser.add_argument("--revision")
    parser.add_argument("--failures", type=int, default=1)
    args = parser.parse_args()
    folder = Path("output")
    if args.action == "prepare":
        result = prepare(folder, args.brief, args.failures)
        print((folder / "preview.md").read_text(encoding="utf-8"))
    else:
        result = decide(folder, args.action, args.revision)
    print(json.dumps(result, indent=2))
