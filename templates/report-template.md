# CASE-XX — Descriptive title

**Status:** Pending / In progress / Complete

**Evidence class:** Real-world email / Published secondary case study / Synthetic exercise

**Analyst:** ToniGift

**Analysis date (UTC):** YYYY-MM-DD

**Source:** Collection URL, exact file path, commit/revision, and acquisition timestamp

**Original message SHA256:** Not collected

## Summary

Two sentences: impersonated party and requested action, followed by the strongest evidence and likely impact. Do not imply compromise occurred without evidence.

## Header findings

| Field | Observation | Evidence / limitation |
| --- | --- | --- |
| From / Return-Path / Reply-To | Not assessed | Defanged excerpts |
| First trusted external hop | Not established | Receiver trust boundary |
| SPF | Not assessed | Raw result, authserv-id, envelope domain |
| DKIM | Not assessed | Raw result, signing domain |
| DMARC | Not assessed | Raw result, alignment |

State whether these are trusted receiver-reported results or unverified sample headers. Missing headers are `not present`, not `fail`.

## Indicators

| Type | Defanged value or SHA256 | Role / evidence reference |
| --- | --- | --- |
| Not collected | — | — |

## URL / attachment analysis

Record local observations, decoded attachment hashes and file types, provider lookup time, existing report date/reference, detection results, and redirects actually observed. Use `not performed` for missing work. Add sanitized relative screenshots or textual excerpts, with captions and evidence IDs. Do not fabricate screenshots or scan results.

## Technique mapping

Technique ID, name, supporting evidence, and any uncertainty. No mapping is acceptable if the evidence does not support one.

## Verdict and confidence

**Verdict:** Not assessed

**Confidence:** Not assigned

Explain the strongest evidence, a plausible alternative explanation, and the remaining gap.

## Recommended actions

Specific containment/search actions proportional to the evidence, user exposure questions, and escalation conditions. State explicitly whether anything was actually performed.

## Evidence and limitations

List evidence IDs, sanitized paths or report references, redactions, and unavailable analysis. Keep the report around one page; retain detailed logs privately.
