# Voice commands
<!-- agent-hint
covers: the intent of the skill, its answers and one sentence for each language
source: __init__.py, locale/*/speedtest_intent.intent, locale/en-US/*.dialog
generated: no
verify: python3 docs/check_examples.py
see: speed-test.md
-->

This page shows what you can say to the skill and what it answers.

## Intent

The skill has one intent, `speedtest_intent.intent`. Each language has its own file with that name in `locale/<lang>/`. Each line of the file is a sentence pattern:

- `(a|b)` means `a` or `b`.
- `(the|)` and `[the]` mean that the word can be absent.

This is the first line of the en-US file:

```text
(run|start|perform|execute|measure) (a|an|the|) (speed test|internet speed test|internet test|internet connection test)
```

Each sentence starts one full test. A question about one speed, such as "what is my upload speed", also gets the download speed and the ping.

## Answers

| When | Dialog file | en-US text |
| :--- | :--- | :--- |
| the test starts | `running.dialog` | "Starting speedtest now, i will be back with the results in a moment." |
| the test ends | `result.dialog` | "Your download speed is {down} Megabit per second and your upload speed is {up} Megabit per second." |
| after the speeds | `ping.dialog` | "ping is {ping} milliseconds" |
| the test fails | `error.dialog` | "There was an error, i could not run a speedtest... sorry." |

`{down}` and `{up}` are speeds in megabits per second. `{ping}` is a time in milliseconds. Each number has two decimals.

## Languages

The table gives one sentence from each language file, and the number of lines in that file.

| Language | Code | Sentence | Lines |
| :--- | :--- | :--- | ---: |
| Portuguese (Portugal) | pt-PT | "teste de velocidade" | 27 |
| Portuguese (Brazil) | pt-BR | "faça um speedtest" | 27 |
| Spanish (Colombia) | es-CO | "haz una prueba de velocidad" | 26 |
| French | fr-FR | "lance un test de débit" | 26 |
| Italian | it-IT | "esegui un test di velocità" | 21 |
| German | de-DE | "wie schnell ist meine Internetverbindung" | 28 |
| Dutch | nl-NL | "meet mijn internetsnelheid" | 24 |
| Danish | da-DK | "kør en hastighedstest" | 25 |
| Kabyle | kab | "xdem speedtest" | 10 |
| Hindi | hi-IN | not supported | |
| Bengali | bn-IN | not supported | |
| Marwari | mwr | not supported | |
| Catalan | ca-ES | "fes una prova de velocitat" | 28 |
| Greek | el-GR | "δοκιμή ταχύτητας" | 2 |
| English | en-US | "run a speed test" | 11 |
| Spanish (Spain) | es-ES | "haz una prueba de velocidad" | 25 |
| Basque | eu-ES | "exekutatu abiadura-froga" | 23 |
| Persian | fa-IR | "آزمایش سرعت اینترنت" | 6 |
| Galician | gl-ES | "proba de velocidade" | 26 |
| Occitan | oc-FR | "executa una pròva de velocitat" | 28 |
| Polish | pl-PL | "wykonać test prędkości" | 18 |
| Russian | ru-RU | "запусти тест скорости" | 2 |
| Swedish | sv-SE | "kör ett hastighetstest" | 22 |
| Turkish | tr-TR | "hız testi çalıştır" | 9 |

The translations are done in [OVOS Localize](https://openvoiceos.github.io/ovos-localize/).

---
[Home](index.md) · [Next →](speed-test.md)
