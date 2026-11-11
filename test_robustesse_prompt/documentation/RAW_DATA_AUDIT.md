# Audit final après reprise

{
  "at_utc": "2026-11-10T21:03:51.300653+00:00",
  "assigned": 1800,
  "received_envelopes": 1800,
  "readable_selections": 1799,
  "per_model": {
    "claude": {
      "selection_readable": 899,
      "schema_valid": 880,
      "response_completed": 888,
      "fully_conformant": 828
    },
    "gpt": {
      "selection_readable": 900,
      "schema_valid": 894,
      "response_completed": 900,
      "fully_conformant": 889
    }
  },
  "unknown_selected_ids": [
    "wording_claude_CON_SFT_021_high_r04_C"
  ],
  "unknown_response_ids": [],
  "duplicates": [],
  "models": {
    "gpt-5.4-mini-2026-03-17": 900,
    "claude-haiku-5-5": 900
  },
  "original_recovered": 289,
  "canceled_retried": 11,
  "original_five_envelopes_unchanged": true,
  "gpt_scores_unchanged": true,
  "all_72_estimates_and_holm_verified": true,
  "usage": {
    "gpt": {
      "responses_with_usage": 900,
      "input_tokens": 1013304,
      "output_tokens": 271065
    },
    "claude": {
      "responses_with_usage": 900,
      "input_tokens": 2092134,
      "output_tokens": 731879
    }
  },
  "usage_cost_usd_ex_tax": 1.2774617000000001,
  "not_invoice": true,
  "conservative_total_reserved_usd": 8.394909380000003,
  "claude_parameters_verification": "Original and resumed submitted objects verified identical; Anthropic response envelopes do not echo all sampling parameters. No claim of independent backend parameter verification.",
  "gpt_returned_parameters_checked": 900
}

Le rapport historique et son audit antérieur sont conservés dans `raw_responses/recovery_20261110/snapshot_1500/`.
