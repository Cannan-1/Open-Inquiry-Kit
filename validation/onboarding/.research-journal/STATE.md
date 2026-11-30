# Research checkpoint 3

2026-11-30T03:44:45.790384+00:00 · SHA-256 d352c71ae30e52360cc22829fb4ac620906069921c9b37010ee21211a398808d

## Problem

Find the exact attainable population variance of two equal-size groups of finite real observations, each with population variance 1. See problem-card.md.

## Authorization

problem-card.md. Current installed executor is authorized to work in this project only; no network, posting, or external edits. Changes to hard conditions or resources are the author's decision.

## Assumptions

Equal group size and equal observation weights. Divide each sum of squares by its population size. Group size is finite and at least two. An infinite endpoint would mean arbitrarily large finite observations/variances.

## Status

PROVED: exact pooled population variance range [1,infinity), with equality at 1 iff the group means agree. Delivery complete.

## Obstacle

None within the sample problem. The groups must have equal size and use population normalization.

## Failed

The pooled variance is not fixed at 1: offset 4 gives 5 with both within-group variances still 1.

## Jobs

None; the Python probe finished synchronously at exit 0.

## Budget

Ten small CPU cases authorized; two probe cases and one reserved hand check used. Seven remain, including one reserved check.

## Next

Read proof.md for the answer; reproduce the exact finite probe with python3 probe.py; use check.md for the separate second-moment reconstruction.

## Evidence

- problem-card.md · 664028fb7d05608b9099febf20636a3b3f9ebbe92b8ab9c86f7ba9ee210e26a5
- plan.md · 4b0e8607acb8709815e06b0cf4ea35638ce31a13cdf6a4202855ab391ccd4ba6
- probe.py · 06f4524479cad5b615176e2a12fe4aa28473dce3c2c66cbc6b161b851920dd7c
- probe-output.json · 87247bfa68cef0f3e105981e8a8d127c0266fb0fc9c20716e93e9f5cd5323dee
- probe-environment.txt · 91fd8ebc1e09bb4d50ac99aa132ae5acfb24aa1fbd6485e8ab4f6612d7ae97f7
- proof.md · d7b2610293640d96f2284fae8dd4b1e521956fd3f95c81421b88ab563f8a8419
- resume-note.md · aeaae54ea73be98052ed2453c59b54c3023e7347d00ef724627e7ed1b4c7a95d
- recovery.log · 42345ce42807a6f8dc2527493830b987f86581767030c39e74e3f60c7eb87b4b
- check.md · 2382d7b2e0e9dab82704c1741be94fc9cdb942867f8fba7e17f0ba83f1f017ae
