# V0 baseline

| File                                             | What it shows                   | Your number                                      |
| ------------------------------------------------ | ------------------------------- | ------------------------------------------------ |
| `docs/v0/conversations.jsonl`                    | Parsed raw exports              | conversations: 300                               |
| `docs/v0/data-report.md`                         | Rung split                      | KB: 101 / Account: 70 / Bug: 30 / Ops: 99       |
| Step 11 score                                    | Classification agreement        | agreement: 276/300 (92.0%)                       |
| `docs/v0/heldout-ids.txt` and `ingest-set.jsonl` | Reserved exam and ingestion set | 50 + 250                                         |
| `kb/facts.md`                                    | Human-confirmed facts           | confirmed rows: 81                               |

The baseline rung split above is conversation-level, using the Step 11 scorer's highest-rung aggregation (`kb` < `account` < `bug` < `ops`); these counts sum to 300 conversations. The issue-level breakdown below is preserved as originally reported and sums to 354 problems across those 300 conversations.

# V0 issue-level rung report

Classified **354 independent problems** across **300 conversations**. Each issue has its own rung; conversation IDs repeat in `rungs.jsonl` when a conversation has multiple problems.

## Rung split (problem-level)

| Rung | Problems | Percent |
|---|---:|---:|
| `kb` | 140 | 39.5% |
| `account` | 79 | 22.3% |
| `bug` | 33 | 9.3% |
| `ops` | 102 | 28.8% |

## Example problems by rung

### kb

- **C-0017:** Can Larkline send each email in the recipient’s local working hours instead of the campaign timezone?
- **C-0023:** Sequence step limit and need for 15 steps.
- **C-0251:** CSV upload is unreadable when exported from Excel as Unicode Text.

### account

- **C-0019:** Two-day follow-up arrives after three days.
- **C-0031:** Signup failed with workspace_create_failed (409).
- **C-0293:** Campaigns are paused and Resume is disabled because of subscription status.

### bug

- **C-0001:** CSV import says the email column is missing although it is the first column and the file was saved as CSV UTF-8 from Excel.
- **C-0002:** The dashboard reply rate shows 140% (56 replies for 40 contacted). Is this a display bug?
- **C-0004:** I paused my campaign but 11 more emails still went out. Why does pause not stop sending?

### ops

- **C-0049:** Growth charge is $129 instead of $99.
- **C-0259:** Provide a signed DPA.
- **C-0297:** Add a VAT number to an already-issued invoice.

## Problems per conversation

| Problems in conversation | Conversations | Total problems |
|---:|---:|---:|
| 1 | 247 | 247 |
| 2 | 52 | 104 |
| 3 | 1 | 3 |
| 4 | 0 | 0 |
| **Total** | **300** | **354** |

Conversations with multiple problems: **53**. Of these, **28** contain problems in different rungs and **25** contain problems in the same rung. **47** conversations have at least two independent problems referenced from the same customer message.

## Vague customer messages

**9** conversations were previously flagged as too vague from the customer message alone. Their full conversation context was sufficient for the existing issue classifications.

## Comparison with the attached example

The attached example shows 419 problems across 300 conversations (105 multi-problem conversations). The current `conversations.jsonl` has 354 issue entries across 300 conversations (53 multi-problem conversations). This report reflects the current file and does not force the example counts.
