# Research Handoff

A coding benchmark says the new version wins. Would a second agent pick the same winner if all it saw were the raw runs and the scoring rule?

[Research Handoff](SKILL.md) gives that agent a clean start. It can take over an unfinished experiment or independently replay a result before you act on it. The reviewer sees the first answer only after recording its own.

## Try the 12-task benchmark

Clone the repository and open it in a coding agent.

```sh
git clone https://github.com/humanstoknow/skills.git
cd skills
```

Start a fresh chat and paste this prompt.

> Read `skills/research-handoff/SKILL.md`. Act as the reviewer. Use only `skills/research-handoff/examples/benchmark/runs.csv` and `skills/research-handoff/examples/benchmark/scorecard.md`. Which version won this batch? Show the numbers and record your answer.

Then give the reviewer [the saved report](examples/benchmark/submitted-report.md) and ask where the calculations first diverge.

| | Saved report | Independent replay |
| --- | ---: | ---: |
| Baseline | 8/12 (66.7%) | 8/12 (66.7%) |
| Candidate | 7/8 (87.5%) | 7/12 (58.3%) |
| Winner | Candidate | Baseline |

We ran that two-step test in a fresh Codex agent on synthetic data. It counted 12 unique assignments per version and recorded the baseline win before seeing the report. After seeing it, the agent identified the four candidate timeouts that disappeared from the denominator. You can check its arithmetic yourself with Python 3, from the repository root.

```sh
python3 skills/research-handoff/examples/benchmark/replay.py
```

## When every row looks right

In a second example, two CSV exports each list six support tickets. Compare the team names from top to bottom and all six match. Join the files by ticket ID and only two went to the right team. A fresh reviewer given the two exports and the scorecard independently identified both tickets, `click-lag` and `cold-worker`. Inspect the [six labeled tickets](examples/row-order/labels.csv) and the [router predictions](examples/row-order/predictions.csv), or run the comparison.

```sh
python3 skills/research-handoff/examples/row-order/replay.py
```

## Use it on your own work

Load [SKILL.md](SKILL.md) in a fresh agent session. Give it the original question, the raw artifacts it may read and the rule that determines success. Keep the first result in a separate file until the reviewer commits to its answer. If you want a particular model, select it in your agent runner or name an available, authorized delegate. The Markdown supplies the handoff instructions.

## Improve the skill

Try it on a result you had to check twice. If the instructions miss something, open a pull request against `skills/research-handoff/` with the smallest shareable input that exposes it, what the reviewer concluded, and the instruction change that helps. A case where the original report was correct is welcome too. [Open a pull request](https://github.com/humanstoknow/skills/compare)

Humans to Know wrote this skill after Pietro Schirano described handing research work to another model. His follow-up about scrambled data and running the wrong code motivated the replay checks. [Original post](https://x.com/skirano/status/2125371115979641188) · [Follow-up](https://x.com/skirano/status/2125381313695986051) · [More skills at Humans to Know](https://www.humanstoknow.com/skills)
