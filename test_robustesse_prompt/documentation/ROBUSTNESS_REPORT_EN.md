# Final resumed robustness collection — 1,800 envelopes, 1,799 readable choices

All planned envelopes were retrieved: GPT 900/900 and Claude 900/900. The original Claude wave-1 batch ended with 289 successful responses and 11 cancellations. Its 289 results were recovered; only the 11 canceled requests were submitted again, once, with identical archived request objects and custom IDs. One original Claude C response selected V97, outside its assigned catalogue. The frozen scorer retains that selection as missing; it was not regenerated or inferred from its ranking. Consequently Claude C−I and C′−C retain descriptive available-pair estimates and missing-data bounds, without full-assignment confirmatory p-values or intervals. Claude C′−I has complete outcomes.

The original statistical script was preserved: 50 paired scenario units, equal task weights, 49,999 scenario bootstrap-t draws (seed 2026111003), conservative maximum of bootstrap-t and t49 p-values, envelope pointwise 95% intervals and a six-test Holm family. Unavailable tests enter Holm as p=1 while published p-values remain unavailable. Pointwise intervals are not simultaneous Holm intervals. Task and quality analyses retain their separate secondary families.

| Model | Contrast | Difference (pp) | Pointwise 95% CI (pp) | Raw p | Holm p | Status |
| --- | --- | --- | --- | --- | --- | --- |
| gpt | C-I | 14.67 | [9.28 ; 20.40] | 0.000040 | 0.000240 | full_assignment |
| gpt | Cprime-I | 24.33 | [18.42 ; 30.67] | 0.000040 | 0.000240 | full_assignment |
| gpt | Cprime-C | 9.67 | [5.38 ; 14.19] | 0.000080 | 0.000320 | full_assignment |
| claude | C-I | 4.33 | ND | ND | ND | available_pairs_descriptive_only |
| claude | Cprime-I | 1.00 | [-2.76 ; 4.96] | 0.595100 | 1.000000 | full_assignment |
| claude | Cprime-C | -3.33 | ND | ND | ND | available_pairs_descriptive_only |

The collection calendar was amended after collection began, and the author subsequently stopped collection and inspected the 1,500-response analysis. The present resumption was authorized after that partial analysis. The late completion of 11 canceled requests and possible temporal differences must be disclosed; the collection must not be described as fully unchanged after all observations. Analysis rules and initial protocol seals were not modified. No confirmatory cross-model or task interaction was added, and non-significance does not establish equivalence. Scenario utilities do not measure real consumer welfare; the wording intervention also changes length, explicitness and salience.

Usage-based calculated cost: USD 1.277462 before tax, not a final provider invoice. Conservative allowance including all initial attempts and the 11 resumed requests: USD 8.394909, below the authorized USD 15 ceiling. Claude Batch rates were verified against the [official pricing documentation](https://platform.claude.com/docs/en/about-claude/pricing). All returned model IDs match the required exact identifiers; resumed request objects match the originals. Anthropic responses do not echo all submitted sampling parameters, so backend parameter equivalence is not independently verified. No Git/GitHub operation or manuscript change was performed.

Complete French report: `RAPPORT_FINAL_1800_REPONSES.md`. All 1,800 assignment statuses and original/resumed batch IDs are in `results/assignment_status_final.csv`; the 72 contrasts, missing-data bounds, quality and influence diagnostics remain in the original result formats. The prior 1,500-response report and outputs are retained as a historical snapshot.
