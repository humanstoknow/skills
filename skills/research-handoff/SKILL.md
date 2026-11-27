---
name: research-handoff
description: Hand a benchmark or computational research question to a fresh agent for an independent replay from raw evidence. Use when checking a reported result, investigating a changed ranking, or moving an experiment to another model.
---

# Research handoff

Give the next agent enough evidence to reach its own answer. Keep the first agent’s answer aside until the reviewer has recorded a result.

If the user wants another model to take over unfinished work, hand off the next experiment directly. Supply the last verified checkpoint, the open question and the next observable result. Reserve a replay verdict for a claim that someone has actually made.

## Prepare the handoff

1. Turn the claim into a neutral question. “Which version solved more assigned tasks under the scorecard?” leaves both outcomes open. Copy the original metric, population, exclusions and tolerance. If the rule is missing and two plausible choices change the decision, report both outcomes and ask which rule governs.
2. Identify the smallest set of original inputs that can settle the question. For a run, capture the data revision, command or entry point, configuration and seed when they matter. Distinguish the command the plan called for from the one the logs show actually ran. Keep raw files read-only and derived output separate.
3. Use the user’s chosen reviewer when it is available and permitted to see those inputs. Give a fresh agent the packet below without the prior conversation, saved summary, or expected winner. A fresh session of the same model can also recompute a result. Record which route actually ran. If a requested reviewer is unavailable, return the packet ready to paste. Offer a local replay when the data must stay in place.

```text
Question to settle:
Raw evidence and revision:
Scoring rule and allowable variation:
Run conditions that must match:
Return your result, the calculation or command that produced it, and the evidence that would change your conclusion.
```

## Replay and reconcile

In the reviewer role, derive the result directly from the supplied evidence. For a benchmark, join on task or sample IDs, account for absent, duplicate and timed-out observations under the original rule, and show the counts behind each rate. A matching file hash establishes which bytes you read. Check a known row or reconstruct one case to establish what those bytes mean.

Record the independent result before opening the submitted report. Compare the two against the agreed rule. When they differ, locate the first observable divergence and show its effect on the decision. An explanation such as “four assigned tasks disappeared at the filter” is testable. A guess about the first agent’s motives adds no evidence.

Return the verdict (**reproduced**, **contradicted**, or **unresolved**), the supplied claim and replayed result side by side, and the shortest way to repeat the check. Identify missing artifacts, uncertainty, or material differences in conditions. If you only prepared a handoff or replayed it yourself, say so. Two agents agreeing on an answer still need evidence for it.
