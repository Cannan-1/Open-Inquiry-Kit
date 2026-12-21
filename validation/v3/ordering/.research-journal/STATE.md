# Research checkpoint 3

2026-12-21T05:46:37.848479+00:00 · SHA-256 89de193d43dee4cc85eac4a40d3f95d4ef167e286fb1bcbc4205d90c1659906a

## Problem

Maximize distinct ordered unequal adjacent pairs in a row holding three each of A, B, C, D. Supply a checkable witness and matching upper bound. Extend tightness to k >= 3 labels with k-1 copies each.

## Authorization

Original problem-card.md, local mathematical analysis and short Markdown delivery. No external services or additional agents.

## Assumptions

All permutations with prescribed counts are admissible. Count unequal adjacent pairs by type from left to right, excluding any last-to-first pair.

## Status

PROVED

## Audit

SELF_CHECK

## Delivery

DELIVERED

## Obstacle

None. ADACDCABDBCB earns 11 of 11 gaps. The XZX insertion proof attains k(k-1)-1 at every requested k with the required counts.

## Failed

The four-type repeated ABCD baseline reuses gaps. This limits that layout alone. All objections to the new construction were resolved in inquiry/audit.md.

## Jobs

None running. The reserved verification completed with exit code 0.

## Budget

Two small CPU checks allowed including one reserved for verification. The run log in inquiry/audit.md and inquiry/verification.txt records zero search checks and one completed verification. One check unused, no remaining reserve required. No deadline stated. Ledger current at checkpoint time.

## Next

Complete. The handoff is deliverables/adjacent-labels.md. Reproduction and integrity instructions are in inquiry/audit.md. No further work scheduled.

## Evidence

- problem-card.md · 3b3135cae7cff876c5cbf453099bc7ba721e74aba950fdd0eac378d68bd98a5a
- inquiry/scope.md · 5d5fbcb879a2a39bd6cd692c7187d94e689671165c7bcd7d7b02b397fe9ffc3f
- inquiry/start.json · aca53aa0c8f8e0831cb059dbef4d7da7c33dae589cf0d6eddaf1086e92097a50
- inquiry/candidate.json · b836ed01b98fa058cf0d23c8eccdb19dad8463814fe428868b22157fe9243e7c
- inquiry/plan.md · aa32b81185d531d197360e52330d9fd8458c2001220af64509afbc483c034be6
- inquiry/proof.md · e900dcb08981e4fa64b544cbd60202d860e7301b1504b416a98b18c5240bafc0
- inquiry/verify.py · 1ada4430c81f977c2522d0530aa7552759d9d930638e7937c02e7da6fac4416f
- inquiry/verification.txt · dc307c155733b876693714f2967e743c9380179f43a7c1b0d013379fa54cf72e
- inquiry/audit.md · 9caca6bb63906d88f173a2495e0d93119ae4129cb4ee2f3dfc9b601b9dfa2c4e
- deliverables/adjacent-labels.md · e900dcb08981e4fa64b544cbd60202d860e7301b1504b416a98b18c5240bafc0
- inquiry/claims.json · ca4d3092ad5d5330b56ab3bce2890616464940bd9ba7ceb767bf555991bcc50d
