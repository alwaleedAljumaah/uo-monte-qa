# UO-Monte QA: adversarial testing for a heads-up poker AI

**Python · statistical benchmarking · test engineering** · IEEE uOttawa × LARUS Poker Bot Hackathon, November 2026
Team UO-Monte placed in the **top 5 of the Best Comeback category**.

Our team built a bot that plays heads-up No-Limit Texas Hold'em under tight limits (2 s per decision, half a CPU,
no network). My teammate owned the bot's strategy. **I owned testing and evaluation**: a fair benchmarking system,
original opponents designed to attack the bot, statistical audits of every proposed strategy change, and the
release check on the bot we submitted. This repository is that work.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results-dark.svg">
  <img alt="Stacked bars of duplicate-pair results for UO-Monte V3.4 against nine practice opponents" src="assets/results-light.svg">
</picture>

| Opponent | Pairs won | Drawn | Lost | Pairs |
|---|---|---|---|---|
| caller | 10 | 0 | 0 | 10 |
| trapper | 8 | 2 | 0 | 10 |
| overfolder | 6 | 4 | 0 | 10 |
| rangebot | 9 | 32 | 9 | 50 |
| bluffer_low | 8 | 54 | 18 | 80 |
| bluffer_mid | 9 | 48 | 23 | 80 |
| adaptive | 10 | 46 | 24 | 80 |
| bluffer_high | 7 | 56 | 27 | 90 |
| pressure | 10 | 45 | 35 | 90 |

*Released bot V3.4, standard rising blinds, seeds 601–640 and 761–810. A pair is the same deck played twice with
seats swapped; winning both matches wins the pair.*

## Highlights

- **Paired-seat benchmark harness** ([`benchmarks/paired_eval.py`](benchmarks/paired_eval.py)): replays each deck
  with seats swapped to cancel card luck, validates every match (chips conserved, one winner, no errors), scores
  duplicate pairs, and reports bootstrap confidence intervals that resample whole seeds.
- **13 original practice opponents** ([`benchmarks/opponents/`](benchmarks/opponents/)): bluffers at three bluff
  rates, a preflop-pressure bot, an adaptive bot that tracks our fold rates, an independent equity-vs-range bot,
  and four regression bots for "bet when checked to" strategies. All use only public game information.
- **About 3,700 benchmark matches** with dev / holdout / sealed seed ranges so results were never tuned on the data
  they were reported on.
- **Release-gate audit** of the submitted bot: byte-identical to the tested version, official validator passed,
  180 fresh matches and 20,000 randomized edge-case game states with zero crashes or illegal moves.
- **Caught real errors before they drove decisions**: a mis-stated minimum-defence formula, whole-hand numbers
  presented as per-decision costs, and a bug where opponents behaved differently depending on the bot's version
  name, which skewed version comparisons.
- **106 automated tests** for the harness and opponents, plus a portable suite runner and a comparison tool that
  refuses to compare runs that did not see identical cards.

## What the testing found

Every later strategy version (V3.5 to V6) failed the team's release rule, so the tested V3.4 was submitted. The bot
is reliable and beats simple opponents, but it loses ground to aggressive preflop raising and folds big river bets
even against frequent bluffers. Its largest leak, rarely betting when the opponent checks, only pays against
opponents that fold often; a fix tuned to one opponent lost to a more balanced one. The full story, with every
correction, is in [`docs/qa/COMBINED-REPORT.md`](docs/qa/COMBINED-REPORT.md).

## Repository

| Path | Contents |
|---|---|
| `benchmarks/` | Harness, suite runner, candidate comparison, stab audit, opponents |
| `tests/` | 106 tests; run `python -m unittest discover -s tests` |
| `docs/qa/` | Every task report (TASK-001 to TASK-010, release gate), results, analysis scripts, checksums, raw logs |
| `CONTRIBUTIONS.md` | Who did what on the team |

## Running matches

The harness drives the organizers' engine (`play.py` and `pokercore/`), which lives in the team repository
[Wriskyzeus/poker-bot-hackathon](https://github.com/Wriskyzeus/poker-bot-hackathon). Copy `benchmarks/` and `tests/`
into a checkout of it, then:

```bash
make install                          # Python 3.10 + eval7
benchmarks/run_suite.sh my_bots/uo_monte /tmp/out/v34 761-780
python3 benchmarks/compare_candidates.py /tmp/out/v34 /tmp/out/candidate
```

## How it was built

I planned the testing strategy, assigned each task, reviewed every result and approved every commit. The code and
analyses were written with Claude (Anthropic) as an AI coding assistant, and each commit credits it as co-author.
The bot itself was written by my teammate with Codex; ChatGPT coordinated tasks between the agents.

## Project history

The QA work was done in November 2026, during the hackathon (submission deadline November 21). During the event I
sent each deliverable to my teammate as an emailed progress report instead of committing it. In December 2026 I
published the same work here as a commit series, one commit per task, and offered the same commits to the team
repository as a pull request. Commit dates show when the work was published, not when it was done.
