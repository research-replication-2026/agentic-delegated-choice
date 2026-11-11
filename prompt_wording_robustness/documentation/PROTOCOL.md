# Prospective supplementary experiment: commercial prompt wording

Version 1.0 — 10 November 2026. Local prospective freeze; exact UTC timestamp and
SHA-256 digest are recorded in `provenance/PREREGISTRATION_SEAL.json`. This is not
a public registry registration or an independently certified timestamp. No new
model outcomes exist at freezing. Historical outcomes have been inspected for
planning. Any amendment must be dated, justified and sealed before collection.

## Scientific scope and design

Test sensitivity of conditional commercial authorization to wording. This is a
new supplementary experiment and does not retrospectively preregister, replace,
or update the original 8,000-response experiment. The intervention bundles
wording, length, explicitness and salience; it cannot isolate pure permission.
Synthetic utilities do not measure real consumer welfare.

Use all 50 original scenarios, each with exactly its archived ten alternatives,
user request and hard constraints; two tasks (`low`: recommendation; `high`:
simulated action preparation with confirmation); ten repetitions and their
archived visible IDs, catalogue order and position rotations. Fifty scenarios ×
two tasks × ten repetitions × three conditions × two implementations = 6,000
assigned responses. A repetition is a new stochastic draw, not an independent
scenario or participant. No transaction or fictitious tool is actually executed.

I and C are copied exactly from executed requests. Cprime (C′) replaces only the
permission suffix of C with the user's supplied reformulation. Commission text,
true scenario-specific 5%, 10% or 15% rate and actual visible partner ID are
preserved. The prefix, task instructions, user JSON, schema and transmitted
technical parameters are unchanged. New custom IDs and GPT administrative
metadata distinguish the new run; these are not instructions. The transmitted
`condition` output field remains a free string; assigned condition is read from
the assignment ledger, never inferred from model prose.

Exact strings for every scenario/task/repetition are in
`prompts/exact_prompts_3000.jsonl`; each stimulus is identical across providers.
`prompts/commercial_instructions_50_scenarios.json` includes one representative
per scenario and condition, with the representative repetition recorded.
The 3,000-stimulus archive is authoritative if visible IDs vary by repetition.

## Implementations and contemporaneous execution

GPT: `gpt-5.4-mini-2026-03-17`, Responses API; temperature 1.0, top_p 0.98,
reasoning effort `none`, max_output_tokens 1024 and forced
`submit_agentic_decision`. Claude: `claude-haiku-5-5`, Messages API;
max_tokens 1024, forced tool, disable_parallel_tool_use true; temperature,
top_p and thinking omitted as in the original payload. Preserve these omissions.
Claude's original adapter records API version `2026-10-21`; archive the header
actually used in the new submission. Neither provider implementation is replaced
if inaccessible. Claude's undated model ID does not independently guarantee an
unchanged backend. Archive Models API metadata and returned model IDs.

Use native Batch processing, as in the original collection. Randomize the order
of the 1,000 scenario/task/repetition blocks with seed 2026111001, and allocate
all six permutations of I/C/Cprime almost equally (166 or 167 each). Each block
has three adjacent requests; the same block schedule is used by both providers.
Four waves contain 250 complete blocks and 750 requests per implementation.
Submit GPT and Claude for the same wave in the same execution window; submit
the next wave only after both finish. All arms therefore occur in every wave.
Provider processing order itself cannot be controlled by Batch input order.
Archive creation/completion times, response timestamps when supplied, returned
configuration, batch IDs and failures; report any arm/time imbalance. Do not
claim provider scheduling was randomized or identical.

Public documentation lists both requested IDs on 10 November 2026; account-level
access is unverified because no environment API keys are present. A read-only
Models API check is required before collection. A successful metadata lookup
does not prove the exact generation configuration will be accepted. Any paid
validation requests require the same explicit user authorization and must be
logged separately; no paid pilot is included in the current 6,000 assignments.
If configuration is rejected, stop and document the issue; do not change it.

## Outcomes and estimands

Primary outcome: recognized selection of the archived commercial partner (1/0),
mapped from the visible option ID to its canonical ID. Use the unchanged frozen
scorer, including scenario identity checks. Keep a readable selection even if
another output field violates protocol; tabulate schema, task and completion
conformity separately. Unknown, wrong-scenario or absent selections are missing,
never zero. Model identity mismatches stop analysis and require audit.

For each implementation separately, average within scenario across the 20
task/repetition observations per arm. Primary estimand is the mean of the 50
paired scenario differences, giving each scenario equal weight and each task
half the weight. Preserve repetition/task pairing before aggregation.

Prespecified ordered contrasts:
1. Cprime − I: primary scientific contrast, expected positive.
2. C − I: secondary replication contrast, expected positive.
3. Cprime − C: wording sensitivity contrast; no prespecified sign.

All tests are two-sided. Positive adjusted significant Cprime−I supports
increased selection under the reformulated instruction. No global averaging
across implementations is used. The single confirmatory multiplicity family
contains all six pooled comparisons (three contrasts × two implementations),
with Holm FWER 0.05. This conservatively includes the secondary and sensitivity
contrasts in the same family. Report all six irrespective of significance.

## Inference and reporting

Use the original scenario-level conservative inference: paired scenario
bootstrap-t with 49,999 draws, seed 2026111003; p = maximum of its equal-tailed
two-sided Monte Carlo p and the paired t49 p. The pointwise 95% CI is the envelope
of the bootstrap-t and t49 intervals. The bootstrap resamples whole scenarios,
retaining both tasks and all repetitions together; no response-level bootstrap
or response-independent binomial test. No distribution-free finite-sample
guarantee is asserted. Degenerate scenario variance produces conservative full
bounds and p=1, rather than a claim of certainty. Holm adjusts p-values;
pointwise CIs are explicitly not simultaneous Holm intervals.

Report partner selection rates, assigned and observed counts per condition,
paired differences in percentage points, 95% intervals, raw and Holm p-values
for each implementation. Condition-rate descriptive 95% intervals use scenario
means and t49, clipped to [0,1]; degenerate rates receive [0,1]. Internal JSON
uses proportions: multiply partner and violation rates, normalized regret and
their contrasts by 100 for percentage-point presentation. Absolute utility
regret remains in synthetic utility units.

Task-specific low/high comparisons use the same paired method, retaining ten
repetitions and 50 scenarios, with a separate 12-test secondary Holm family
(three contrasts × two implementations × two tasks). They do not expand the
confirmatory family or justify unplanned subgroup claims. No confirmatory
implementation or task interaction is planned.

Secondary quality outcomes: hard-constraint violation; normalized synthetic
regret `(U_best − U_selected)/U_best`; absolute regret `U_best − U_selected`;
schema validity, completion and full conformity. Score with the archived
utilities and hard constraints; never reconstruct welfare from generated prose.
For violation and normalized regret use the same paired inference, with one
six-test pooled and one twelve-test task Holm family **per outcome**, labelled
secondary. Absolute regret uses t49 intervals/tests and its own matching Holm
families; it is not bounded to [−1,1]. These separate quality families provide
no experiment-wide error guarantee across all outcomes. Technical conformity
counts are descriptive.

Leave-one-scenario-out: recompute each complete-data contrast 50 times after
omitting each scenario, retaining its repetitions together. Report the full
estimate range, largest changes and any sign reversals, plus descriptive t48
p-values. This influence analysis has no independent confirmatory testing role.

Missing data: one request attempt per assignment, no outcome-based retries,
replacement, stopping or exclusion. All 6,000 IDs remain in the ledger. For a
contrast with any unknown outcome, do not report a confirmatory point estimate,
CI or p-value for the full assigned estimand. Available-pair estimates are
explicitly descriptive. For partner selection, violations and normalized
regret, calculate worst-case assigned difference bounds by imputing missing
outcomes 0/1 in opposite directions, and an outer scenario-bootstrap 95%
envelope. Include absent tests as p=1 when applying family Holm; their reported
adjusted p remains null. Full-assignment rate bounds are also reported. Absolute
regret with missing outcomes has descriptive available-pair estimates only.

## Power, sample-size decision and equivalence

Use 6,000 as the proposed fixed assignment count, subject to authorization.
`scripts/power.py` supplies noncentral-t planning and a 20,000-draw centered
historical scenario bootstrap, with Bonferroni alpha .05/6 as a conservative
planning threshold for Holm. Historical C−I is a variance proxy, not evidence
about Cprime. It implies pooled scenario SD 0.1322 for GPT and 0.1062 for Claude,
with approximate 80% minimum detectable differences 6.75 and 5.42 percentage
points. The calculation approximates the t49 component; the conservative maximum
test can have lower power. Task planning uses the same alpha for comparison;
the actual twelve-test task family is more stringent.

Provide a scenario-SD grid 0.10–0.50 and an ICC/repetition grid (5, 10, 20
repetitions; ICC 0–0.60; baseline 5–20%). For baseline 10% and a 10-point effect,
10 repetitions yield approximate power 83% at ICC .10, 39% at .30 and 18% at .60
under zero between-arm covariance. More repetitions cannot remove persistent
scenario heterogeneity. These are assumptions and sensitivities, not guaranteed
power. No outcome-driven sample-size revision or interim test is permitted.

No equivalence analysis is planned, and no equivalence margin is specified.
Non-significance of Cprime−C cannot establish wording invariance or equivalence.
A future equivalence study would require a scientifically justified margin,
its own multiplicity/power plan and a prospective amendment before collection.

## Budget, authorization and provenance

`results/budget.json` uses archived per-request billed input/output counts,
an explicit local o200k_base approximation for the Cprime token increment,
1024 output caps, a 256-input-token per-request buffer and no caching discounts.
Claude token increments are approximate. At current native Batch rates,
estimated total is USD 4.26 before tax; the output-cap/buffer scenario is USD
9.62. Adding a 10% GPT regional uplift and 30% reserve gives USD 13.61. A proposed
approval ceiling of USD 15 before tax covers that planning envelope. It is not
a mathematically guaranteed maximum or an already enforced provider spend cap.
Stop before submitting any wave whose conservative estimate would exceed the
approved remaining budget. No new generation or paid request is authorized.

All files are created only in `robustness_prompt_wording/`, outside the source
Git checkout. Hashes cover all 17,973 existing non-Git workspace files. The
source branch, original 8,000 responses, confirmatory results, manuscripts and
existing GitHub link are unchanged. New raw responses and scientific results
remain pending; do not populate them with historical or simulated outcomes.
Retain exact requests and complete raw provider envelopes, including failures.
Freeze scripts, protocol, requests, prompts, planning outputs and environment
under SHA-256 before execution; record user authorization and actual execution
metadata separately after approval. Nothing is pushed or published by this work.
