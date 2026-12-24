# Speedtest
<!-- agent-hint
covers: what the speedtest skill does, how to install it, and what to say to it
source: __init__.py, locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill measures the speed of your internet connection when you ask for it. It speaks the download speed, the upload speed and the ping. The test uses [speedtest-cli](https://github.com/sivel/speedtest-cli) and the servers of speedtest.net.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-speedtest
```

Run it in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The stable release on PyPI needs `ovos-workshop` below version 8, does not speak the ping and matches other sentences. `--prerelease=allow` installs the release that these pages describe.

The skill needs an internet connection. It has no settings.

## What to say

Each of these sentences starts the same test:

- "run a speed test"
- "test my internet speed"
- "how fast is my wifi"
- "what is my download speed"
- "internet speed test"

The skill answers with these sentences:

| When | It answers |
| :--- | :--- |
| the test starts | `Starting speedtest now, i will be back with the results in a moment.` |
| the test ends | `Your download speed is {down} Megabit per second and your upload speed is {up} Megabit per second.` |
| after the speeds | `ping is {ping} milliseconds` |
| the test fails | `There was an error, i could not run a speedtest... sorry.` |

`{down}`, `{up}` and `{ping}` are the measured numbers, with two decimals.

Other languages work the same way: "teste de velocidade" (pt-PT), "lance un test de débit" (fr-FR), "wie schnell ist meine Internetverbindung" (de-DE). [Voice commands](docs/voice-commands.md) has a sentence for each language.

The result is the speed that your device reaches. It depends on the network adapter of the device, so it can be lower than the speed of your internet connection.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | the intent, the answers and a sentence for each language |
| [What a test does](docs/speed-test.md) | the steps of a test, the screen and faceplate output, and the data sent to speedtest.net |
| [Technical manual](https://openvoiceos.github.io/beta-technical-manual/skill-examples-utilities/) | this skill among the other utility skills of OpenVoiceOS |

## Credits

- Lukas Gangel ([luke5sky](https://github.com/luke5sky)) wrote the original skill.
- The wifi speed animation is from [flaticon.com](https://www.flaticon.com/free-animated-icon/wifi-speed_15591468).

## License

[Apache License 2.0](LICENSE)
