#!/usr/bin/env python3
"""Compare V0 rung predictions with labels, using conversation links as identity."""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RUNGS = ("kb", "account", "bug", "ops")
RUNG_PRIORITY = {rung: index for index, rung in enumerate(RUNGS)}
TS_RE = re.compile(r"(?:#ts=|\s)(\d+\.\d+)$")


def read_jsonl(path):
    rows, malformed = [], 0
    try:
        lines = Path(path).read_text(encoding="utf-8-sig").splitlines()
    except OSError as exc:
        raise SystemExit(f"Cannot read {path}: {exc}")
    for line_no, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError("record is not an object")
            rows.append((line_no, value))
        except (json.JSONDecodeError, ValueError):
            malformed += 1
    return rows, malformed


def link_key(link):
    """Normalize source links; Slack thread timestamps are stable across exports."""
    if not isinstance(link, str) or not link.strip():
        return None
    link = link.strip().replace("\\", "/")
    match = TS_RE.search(link)
    if match:
        return ("ts", match.group(1))
    message_id = re.search(r"<([^<>]+)>", link)
    if message_id and "support.mbox" in link:
        return ("email", message_id.group(1))
    # Call links identify a call file. Split call problems remain inherently ambiguous.
    call = re.search(r"(?:^|/)exports/calls/([^/# ]+\.json)", link)
    if call:
        return ("call", call.group(1))
    return ("link", link.removeprefix("environment/"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", help="V0 issue-level predictions JSONL")
    parser.add_argument("labels", help="Ground-truth labels JSONL")
    parser.add_argument("--generated", default="docs/v0/conversations.jsonl")
    parser.add_argument("--reference", default="environment/conversations.jsonl")
    args = parser.parse_args()

    generated, bad_gen = read_jsonl(args.generated)
    reference, bad_ref = read_jsonl(args.reference)
    predictions, bad_pred = read_jsonl(args.predictions)
    labels, bad_labels = read_jsonl(args.labels)
    malformed = bad_gen + bad_ref + bad_pred + bad_labels

    generated_links = defaultdict(set)
    for _, row in generated:
        key = link_key(row.get("link"))
        if key is not None and isinstance(row.get("id"), str):
            generated_links[row["id"]].add(key)
    ref_ids = defaultdict(set)
    for _, row in reference:
        key = link_key(row.get("link"))
        if key is not None and isinstance(row.get("id"), str):
            ref_ids[key].add(row["id"])
    gen_to_ref = {}
    for gid, keys in generated_links.items():
        matches = {rid for key in keys for rid in ref_ids.get(key, ())}
        if len(matches) == 1:
            gen_to_ref[gid] = next(iter(matches))

    label_by_id = defaultdict(list)
    for _, row in labels:
        if not isinstance(row.get("id"), str) or not isinstance(row.get("rung"), str):
            malformed += 1
            continue
        label_by_id[row.get("id")].append(row.get("rung"))
    predictions_by_truth = defaultdict(list)
    unmappable = invalid = 0
    for _, row in predictions:
        gid, rung = row.get("id"), row.get("rung")
        if (not isinstance(gid, str) or not isinstance(rung, str)
                or not isinstance(row.get("reason"), str)):
            malformed += 1
            continue
        if rung not in RUNGS:
            invalid += 1
            continue
        rid = gen_to_ref.get(gid)
        if rid is None:
            unmappable += 1
            continue
        predictions_by_truth[rid].append(rung)

    ambiguous = 0
    comparable = []
    for rid, preds in predictions_by_truth.items():
        truths = label_by_id.get(rid, [])
        if len(preds) > 1:
            # Predictions describe issues; labels describe source conversations.
            # Collapse to the highest rung required by any issue, matching the
            # V0 escalation ladder and counting the source conversation once.
            ambiguous += 1
        if len(truths) != 1:
            ambiguous += 1 if len(truths) > 1 else 0
            continue
        if truths[0] not in RUNGS:
            invalid += 1
            continue
        if not preds:
            continue
        predicted = max(preds, key=RUNG_PRIORITY.__getitem__)
        comparable.append((truths[0], predicted))

    matrix = {actual: Counter() for actual in RUNGS}
    per_rung = {r: [0, 0] for r in RUNGS}  # correct, actual support
    correct = 0
    for actual, predicted in comparable:
        matrix[actual][predicted] += 1
        per_rung[actual][1] += 1
        if actual == predicted:
            correct += 1
            per_rung[actual][0] += 1

    total = len(comparable)
    pct = lambda n, d: f"{(100*n/d):.1f}%" if d else "N/A"
    print(f"Overall agreement: {correct}/{total} ({pct(correct, total)})")
    print("\nPer-rung agreement:")
    for rung in RUNGS:
        hit, count = per_rung[rung]
        print(f"{rung + ':':<9}{hit}/{count} ({pct(hit, count)})")
    print("\nConfusion Matrix (rows=actual, columns=predicted):")
    print(f"{'Actual \\ Pred':<14}" + "".join(f"{r:>10}" for r in RUNGS))
    for actual in RUNGS:
        print(f"{actual:<14}" + "".join(f"{matrix[actual][pred]:>10}" for pred in RUNGS))
    print(f"\nTotal evaluated records: {total}")
    print(f"Malformed records: {malformed}")
    print(f"Unmappable records: {unmappable}")
    print(f"Invalid rung values: {invalid}")
    print(f"Ambiguous multiple-issue records: {ambiguous}")


if __name__ == "__main__":
    main()
