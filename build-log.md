# Build log
## <date> · <rung> · <decision point>
Decision:       what I decided, in one line
Why:            the reason, with a number if I have one
I rejected:    the other option, and why not
Still unsure:   anything I want to come back to

## 2026-12-19 · Step 8 · raw export normalization
Decision:       Parsed the raw Slack, email, and call exports into `docs/v0/conversations.jsonl`.
Why:            The user approved the export findings and one-conversation-per-problem samples before the full parse. The output has 305 records: 150 Slack threads, 100 email threads, and 55 call problems. Five calls contained independently actionable problems and were split into separate conversation rows.
I rejected:     Reading or comparing against `environment/conversations.jsonl`; the Step 8 instructions explicitly prohibit it.
Still unsure:   115 records have `solved: null` because the exported exchange does not establish a clear outcome. This includes 70 Slack threads, 37 email threads, and 8 call problems.

Handling:       Slack replies were joined across daily files by `thread_ts`. Email messages were grouped by `In-Reply-To` and quoted history was removed from message bodies. Call greetings were omitted from normalized messages when they preceded the customer request. Call problems explicitly raised as separate requests were split while preserving source order and using the same call file link.
Excluded:       101 Slack channel-join events, 4 standalone staff announcements, and the two Slack metadata files (`channels.json` and `users.json`).
Validation:     Confirmed 305 JSONL records, the README field order, boolean-or-null `solved` values, and 0 broken source links. No reference dataset or evaluation labels were read.
Limitations:    The call splits and solved values use explicit transcript evidence and deterministic rules. Slack and email rows follow their exported thread boundaries. A few such threads contain multiple separate questions, and I kept them together where replies were interleaved or could not be assigned to each question with confidence. This means some Slack/email rows may still cover more than one problem. Where a thread ends without a clear customer confirmation or completed action, the outcome remains null.

## 2026-12-19 · Step 9 · reference comparison
Decision:       Compared `docs/v0/conversations.jsonl` with `environment/conversations.jsonl` by canonicalized source link, without changing either dataset.
Why:            All 300 reference records matched a generated record by link (300/300, 100% link coverage). The generated dataset has 5 additional records and no reference records missing. The five extras are retained call-problem splits.
I rejected:     Treating link coverage or text similarity as a single overall accuracy score; these measure different things and do not establish semantic correctness.
Still unsure:   The 20 solved-status disagreements and the question wording differences need transcript-level review; the reference is a comparison target, not proof of correctness.

Comparison:     Solved values agree on 280 of 300 matched records (93.3% agreement); 20 differ (6.7%). Question similarity uses Python `difflib.SequenceMatcher` after case-folding and whitespace normalization. 296 of 300 matched questions (98.7%) score at least 0.60; 4 score below 0.60. This cutoff is a screening threshold, not a semantic accuracy measure. The three lowest-scoring full record pairs are in `tmp/v0-parse/comparison_worst_three_full.md`.
Scope:          Counts use link-matched records. The 5 extra records are outside the 300 matched comparison. No overall accuracy claim is made for question meaning or conversation quality.

## 2026-12-22 · Step 12 of 71 · outcome sentence and MVP prioritisation
Decision:       Set the outcome as giving accurate, reliable answers to more than 50% of Meera's customer questions without false information about pricing, policies, accounts, or services that could cost the business money. V1 will handle KB questions; V2 will extend support to account-related questions.
Why:            KB questions represent 37% of the dataset and account-related questions 19.7%. Together, V1 and V2 cover approximately 56.7% of the 300 conversations, exceeding the outcome threshold.
I rejected:     Choosing the MVP only by conversation volume or by which feature is easiest to build. If Bug represents 96% of conversations, prioritise its investigation and escalation. If Bug represents 10% of conversations but generates 90% of revenue, prioritise it by business value. If Ops represents 80% of conversations, investigate whether a structured operational workflow or refund form suits the work better than an AI assistant.
Still unsure:   Reconsider the first rung if another category has significantly greater business value or customer impact than KB. V0 data shows where demand exists; business value and customer outcomes determine what to build first, and the MVP should change when the underlying numbers change.

V0 · facts. Resolved 6 contradictions. Left 9 rows unconfirmed. Owner: Yashika M S.
