# What a test does
<!-- agent-hint
covers: the steps of one speed test, the device output, the data sent to speedtest.net and the failure path
source: __init__.py, gui/all/wifi-speed.gif
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md
-->

This page shows the steps of one test, what the device shows, and what goes to speedtest.net.

## Steps

```mermaid
flowchart TD
    A[speak running.dialog] --> test
    subgraph test [speed test]
        B[select a test server] --> C[measure download]
        C --> D[measure upload]
        D --> E[send the result to speedtest.net]
        E --> F[show the speeds]
        F --> G[speak result.dialog and ping.dialog]
    end
    test -- a step raises an error --> H[speak error.dialog]
    test -- all steps pass --> I[reset the faceplate and release the screen]
    H --> I
```

1. The skill speaks that the test starts.
2. speedtest-cli gets its configuration and the server list from speedtest.net.
3. It selects the server with the lowest latency among the closest servers.
4. It measures the download speed, then the upload speed.
5. It sends the result to speedtest.net to make a share image. The skill does not use the link to that image.
6. The skill shows the speeds, then speaks them and the ping.

The skill waits while it speaks the speeds and the ping. Then it waits two seconds more and releases the screen.

## Screen

On a device with a GUI, the skill shows the animation `gui/all/wifi-speed.gif` during the test. After the test it shows this text:

```text
UP: {up} MB/S
DOWN: {down} MB/S
```

The values are megabits per second, not megabytes per second, although the label is `MB/S`.

## Faceplate

The skill also sends commands for the mouth and the eyes of a Mycroft Mark 1 faceplate. They have an effect only on a device that has one. The skill makes these calls on `self.enclosure`, in this order. Each call sends an `enclosure.*` bus message.

| Call | What it does |
| :--- | :--- |
| `deactivate_mouth_events` | stops the mouth movement that follows speech |
| `mouth_think` | shows the thinking animation |
| `eyes_look("d")` | the eyes look down during the download |
| `eyes_look("u")` | the eyes look up during the upload |
| `eyes_narrow` | narrows the eyes when the test ends |
| `mouth_text` | shows the two speeds, scrolled as needed |
| `eyes_fill(100)` | fills the eyes |
| `activate_mouth_events` | permits the mouth movement that follows speech |
| `mouth_reset` | resets the mouth |
| `eyes_reset` | resets the eyes |

The last three calls run after a failed test too.

## Data sent to speedtest.net

The test exchanges data with speedtest.net and with the selected test server. To select that server, it first sends latency requests to up to five of the closest servers. All these servers see the public IP address of your network. The share step sends the ping, the two speeds, the server ID and the byte counts to speedtest.net.

A test transfers data in both directions for the measurement. Consider this on a metered connection.

## Failures

If a step raises an error, the skill speaks `error.dialog` and does not write the cause to the log. This includes the share step: if speedtest.net refuses the result, you hear the error and not the speeds.

A failed request to the test server raises no error, because speedtest-cli ignores it. The skill can then speak a speed that is too low or `0.00`, or a ping of `1800000.00` milliseconds.

To find the cause, run `speedtest-cli --share --no-pre-allocate` on the device, in the environment that runs OpenVoiceOS. It does the same network steps as the skill. If a step raises an error, the command prints it. If requests to the test server fail, the command prints no error, but the speeds are low or zero, or the ping is very high.

---
[← Prev](voice-commands.md) · [Home](index.md)
