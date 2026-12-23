# V1 handoff - from V0 baseline

## V0 baseline

The V0 normalized dataset contains **300 source conversations**. Applying the Step 11 scorer's highest-rung aggregation once per conversation gives:

| Rung | Conversations |
|---|---:|
| KB | 101 |
| Account | 70 |
| Bug | 30 |
| Ops | 99 |
| **Total** | **300** |

The existing `docs/v0/data-report.md` also records the issue-level split: KB 140, Account 79, Bug 33, Ops 102, totaling 354 independent problems. The two splits use different units; the table above is conversation-level.

The latest recorded Step 11 scorer run is **276/300 agreement (92.0%)**. Its diagnostics were 10 malformed, 0 unmappable, 0 invalid rung values, and 53 multiple-issue conversations aggregated and evaluated. No scorer output file is saved in the project; this is the latest run reported in the working session.

## Outcome sentence

“Set the outcome as giving accurate, reliable answers to more than 50% of Meera's customer questions without false information about pricing, policies, accounts, or services that could cost the business money.”

This sentence is copied from the Step 12 decision in `build-log.md`.

## V1 objective

Build a screen where Meera pastes a customer message and receives a cited draft. V0 preparation is complete; the V1 customer-support assistant has not yet been built.

## Data and facts

- Ingest set: `docs/v0/ingest-set.jsonl` (250 conversations)
- Held-out IDs: `docs/v0/heldout-ids.txt` (50 IDs)
- Approved facts: `kb/facts.md` (81 confirmed rows; 9 remain unconfirmed)

The 50 held-out IDs map to the 50 source conversations excluded from the 250-record ingest set.

## Project rules from `AGENTS.md`

- Never open, read, list, search, or expose anything in `environment/answers/`.
- Read only the `id` field from `environment/eval/heldout.jsonl`.
- Nothing from `docs/v0/heldout-ids.txt` may ever be stored in the knowledge base.
- Every ingest must run the same held-out exclusion check and show the result.
- Never print, log, or commit secrets; `.env` is not to be committed.
- Do not create accounts or enter passwords or keys.
- Keep work within approved Genesis tasks.

## Handoff workflow note

No project `/handoff` workflow was found. This handoff was prepared as `docs/v1/handoff.md` for review.
