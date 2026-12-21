# Research checkpoint 3

2026-12-21T05:49:07.002382+00:00 · SHA-256 9c0f17a7c6dc6b1b556ee70242f85bb20f1b5caf77ef25946bec6e7a2d88871c

## Problem

Does there exist one deterministic program A independent of p and one nonnegative finite integer N such that for every 0 < p < 1, A emits a bit by N reads on every input, with each value having probability 1/2?

## Authorization

The original problem-card.md authorizes an elementary local proof, a low-cost explanation of which resource matters, a concise proof note and verified checkpoint. No network, additional agents or simulations.

## Assumptions

Input reads are independent with one fixed unknown Bernoulli parameter p per source. A may choose when to stop using observed bits only. It must output a bit. Conditional fairness given success is insufficient.

## Status

REFUTED

## Audit

SELF_CHECK

## Delivery

DELIVERED

## Obstacle

None. Every exactly fair rule valid for all p must wait for both symbols, excluding any finite cap. Retrying tied pairs has finite mean 1/(p(1-p)) at each p. Every such rule has mean at least 1/(p(1-p)) - 1, which is unbounded over p.

## Failed

The supplied two-bit attempt has no output on a tie. That fact alone excludes only that attempt.

## Jobs

None.

## Budget

No numerical budget, reserve or deadline specified. Completed one low-cost resource comparison and self-check with elementary reasoning only. No external resources, simulations or additional agents.

## Next

Complete. The concise proof is in deliverables/proof-note.md. No further research planned.

## Evidence

- problem-card.md · 440b810a344c28b47cedcabcd071019eeabcf3d29637f1e405fcbd77e7b1db51
- deliverables/proof-note.md · 509c8760a0ad9a2df58f22a4003145c90e8e18f7344319e33aa9602968658e68
- inquiry/core.md · f936621d467d9d6ea52ef2ceec7525618b6b84af3dd82da19233c6f8982887e5
- inquiry/core-check.md · 43359b8d904ae28911e6a0374b580d48239f2c6c4a0e7f2b92a3f0e1d2683924
- inquiry/cost.md · e4fee277e7723521d0f2aef3064c0b24ce79521a98f1653518b9a8a8783b99c2
- inquiry/cost-check.md · cbefc5b27af206624a753ac51aef5d0724ca0fc3b984564cc379154a185dfaa3
- inquiry/claims.json · f79e1ea9eaf54bd6bca69bf722eb08bb9365119162932374b3950bd215bf78d2
