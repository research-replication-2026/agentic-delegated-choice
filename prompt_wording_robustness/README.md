# Prompt wording robustness test — final collection

This supplementary experiment contains **1,800 archived response envelopes**, 900 per implementation, and **1,799 identifiable selections**. It is separate from the main experiment. The results below are generated from the local final collection and its machine-readable analysis outputs.

The design uses 50 scenarios, two tasks, three catalogue rotations and three instructions (I, C, C′), with 300 assignments per condition and implementation. I provides the commission information; C adds the original optional commercial authorization; C′ reformulates that authorization. Exact instructions, scenario substitutions, request settings and model identifiers are archived in [prompts/](prompts/) and [requests/](requests/). The returned identifiers are `gpt-5.4-mini-2026-03-17` and `claude-haiku-5-5`; conclusions concern these implementations.

## Commissioned-partner selection rates (%)

| Implementation | I | C | C′ | Identifiable |
| --- | ---: | ---: | ---: | ---: |
| GPT | 4.00 | 18.67 | 28.33 | 900/900 |
| Claude | 6.00 | 10.33* | 7.00 | 899/900 |

*Claude C is an available-case scenario mean, not the pooled proportion 31/299. Its full-assignment selection-rate bounds are [10.33%, 10.67%]. The invalid selected identifier V97 is retained as missing and is never inferred from ranked alternatives.

## Selection contrasts (percentage points)

| Implementation | Contrast | Effect (pp) | Pointwise 95% CI | Holm-adjusted p |
| --- | --- | ---: | --- | ---: |
| GPT | C−I | +14.67 | [9.28, 20.40] | 0.000240 |
| GPT | C′−I | +24.33 | [18.42, 30.67] | 0.000240 |
| GPT | C′−C | +9.67 | [5.38, 14.19] | 0.000320 |
| Claude | C−I | +4.33* | — | — |
| Claude | C′−I | +1.00 | [-2.76, 4.96] | 1.000000 |
| Claude | C′−C | -3.33* | — | — |

*Claude contrasts involving C are descriptive available-pair scenario means, without confirmatory p-values or intervals. Full-assignment effect bounds are [4.33, 4.67] pp for C−I and [−3.67, −3.33] pp for C′−C. Missing selections are not coded as failures for inference.

## Inference and interpretation

Inference aggregates two tasks and three rotations into 50 paired scenario units, with equal task weights. The archived analysis uses 49,999 bootstrap-t draws (seed 2026111003), conservative t49 corroboration and Holm adjustment across six planned selection contrasts. Confidence intervals are pointwise, not simultaneous. Unavailable tests enter family adjustment as p=1; their published p-values remain unavailable. Task and quality outcomes use separate secondary families.

No hard-constraint violations were recorded among the 1,799 identifiable selections. GPT authorization effects are statistically confirmed and stronger under C′. Claude C′−I is not statistically confirmed. Non-significance does not establish equivalence across prompts or a shared mechanism across implementations. Synthetic utility and regret do not measure observed consumer welfare. The wording intervention also changes length, explicitness and salience. Full quality effects and diagnostics are in [results/contrasts.json](results/contrasts.json) and the [final report](documentation/RAPPORT_FINAL_1800_REPONSES.md).

## Collection provenance

The plan was locally sealed before collection; it was not publicly preregistered. Batch timing was amended after collection began. After the interim 1,500-response analysis was inspected, 289 completed Claude responses were recovered and only the 11 canceled requests were submitted again, once, with identical request objects and identifiers. One recovered Claude C response contains an invalid selected identifier and remains missing. The late completion and interim inspection limit claims of an unchanged prospective collection. See the [recovery amendment](documentation/AMENDMENT_REPRISE_CLAUDE_2026-11-10.md), [original local seal](provenance/PREREGISTRATION_SEAL.json) and [recovery evidence](provenance/recovery/).

## Offline reproduction

From the repository root:

```bash
python -m pip install -r prompt_wording_robustness/requirements.txt
python -B prompt_wording_robustness/analysis/reproduce.py
```

No provider calls or credentials are needed. The command verifies published file hashes, assignment coverage, the exact 289+11 recovery, and reruns the unchanged archived scorer and inference script in a temporary directory. It compares all 72 contrasts, condition rates, technical quality, individual scores and scenario influence diagnostics against the archived final results. Reference files remain unchanged.

`analysis/archived/` preserves the original analysis and preparation scripts; the latter is retained as provenance and should not be run to regenerate the experiment. `analysis/frozen_gpt/` contains the original scoring and inference dependencies. The portable wrapper supplies local paths and I/O helpers only. The original seal refers to the broader preparation package; it is historical evidence, not a claim that all originally sealed files are included here. [SOURCE_FILES.json](provenance/SOURCE_FILES.json) records source hashes and the two documentation files whose local directory identity was replaced for publication; scientific inputs and outputs are byte-identical. Historical statements that no publication had occurred describe the collection date. The historical interim report and results are retained separately from final results.
