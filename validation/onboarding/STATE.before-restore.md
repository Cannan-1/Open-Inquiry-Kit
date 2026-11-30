# Research checkpoint 2

2026-11-30T03:43:53.380994+00:00 · SHA-256 5aea1ef86ec50eabbd3dd532a148023cb6300af71414f07d3436a1f6e6fe545d

## Problem

Find the exact attainable population variance of two equal-size groups of finite real observations, each with population variance 1. See problem-card.md.

## Authorization

problem-card.md. Current installed executor is authorized to work in this project only; no network, posting, or external edits. Changes to hard conditions or resources are the author's decision.

## Assumptions

Equal group size and equal observation weights. Divide each sum of squares by its population size. Group size is finite and at least two. An infinite endpoint would mean arbitrarily large finite observations/variances.

## Status

PROVED candidate: the exact range is [1,infinity); the lower endpoint holds iff the means agree.

## Obstacle

The translation mechanism and full range have been derived. Reconstruct by second moments and independently check the hand arithmetic before final handoff.

## Failed

The pooled variance is not fixed at 1: offset 4 gives 5 with both within-group variances still 1.

## Jobs

无

## Budget

Ten small CPU cases total, two used (d=0 and d=4), two reserved for checking. No live process.

## Next

Recover from this saved record, then verify with the independent second-moment expansion and hand arithmetic.

## Evidence

- problem-card.md · 664028fb7d05608b9099febf20636a3b3f9ebbe92b8ab9c86f7ba9ee210e26a5
- plan.md · 4b0e8607acb8709815e06b0cf4ea35638ce31a13cdf6a4202855ab391ccd4ba6
- probe.py · 06f4524479cad5b615176e2a12fe4aa28473dce3c2c66cbc6b161b851920dd7c
- probe-output.json · 87247bfa68cef0f3e105981e8a8d127c0266fb0fc9c20716e93e9f5cd5323dee
- probe-environment.txt · 91fd8ebc1e09bb4d50ac99aa132ae5acfb24aa1fbd6485e8ab4f6612d7ae97f7
- proof.md · d7b2610293640d96f2284fae8dd4b1e521956fd3f95c81421b88ab563f8a8419
