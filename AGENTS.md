# ovos-skill-speedtest

OpenVoiceOS skill that measures the speed of the internet connection with `speedtest-cli`. It speaks the download speed, the upload speed and the ping.

## Map

| Path | Content |
| :--- | :--- |
| `__init__.py` | the whole skill: `SpeedTestSkill`, one intent handler |
| `locale/<lang>/` | `speedtest_intent.intent`, the dialog files and `skill.json` |
| `gui/all/wifi-speed.gif` | the animation shown during a test |
| `test/unittests/` | plugin discovery, skill loading, dialog slots |
| `test/end2end/` | routing and spoken output on ovoscope, with golden and negative sentences for each language |
| `docs/` | user pages, index in `docs/index.md`, and the script that checks them |

The repository root is the package `ovos_skill_speedtest` (`package-dir` in `pyproject.toml`). The entry point is `ovos-skill-speedtest.openvoiceos` in the group `opm.skill`.

## Setup and test

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/unittests        # .github/workflows/build-tests.yml and coverage.yml
.venv/bin/pytest test/end2end          # .github/workflows/ovoscope.yml
ruff check .                           # .github/workflows/lint.yml
python3 docs/check_examples.py         # standard library only, Python 3.11 or later
```

The end-to-end tests replace `speedtest.Speedtest` with a stub, so they measure nothing.

## Rules

- Open pull requests against `dev`. Never edit `version.py`: the release workflow writes it.
- Each locale with an `.intent` file has a `golden_utterances_<lang>.jsonl` file, and ships each `.intent` file of en-US (`test/end2end/test_golden_utterances.py`).
- Each intent of a locale has golden rows (same file).
- A golden row that routes elsewhere is skipped. The run fails when the routing rate is below `ovoscope_min_routing_rate` in `pyproject.toml`.
- Each en-US dialog file has one line, and no two dialogs share a line (`test/end2end/test_intents_en_us.py`).
- `result.dialog` takes the slots `down` and `up`, with two decimals (`test/unittests/test_result_dialog_slots.py`). `ping.dialog` takes `ping` (`test/unittests/test_ping_dialog.py`).
- The en-US locale must exist (`.github/workflows/skill-check.yml`).
- After a change of a page, a locale file or the skill, run `python3 docs/check_examples.py`.
