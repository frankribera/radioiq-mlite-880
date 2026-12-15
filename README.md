# RadioIQ for MLite-880

**Your radio. Your AI. Connected.**

An independent, Linux-based software platform by Frank Ribera that transforms the MLite-880 into a remotely accessible, AI-connected software-defined radio.

Designed for Raspberry Pi, Linux desktops, mini PCs and other compatible Linux systems, RadioIQ combines advanced spectrum analysis, live audio streaming, automatic speech transcription, intelligent reception logging and AI integration. Linux is the primary target platform; Raspberry Pi 5 is the tested reference hardware.

## Development status

A working personal prototype exists. The portable public implementation is in preparation; this is not yet an installable release.

## Features and roadmap

- CAT control and remote frequency/mode selection
- Browser-based console, spectrum and waterfall
- Audio streaming and local speech transcription
- Call sign detection and reception mapping
- Frequency discovery, favorites and historical logging
- Authenticated REST API and MCP integration

## Architecture

MLite-880 → CAT/audio adapters → RadioIQ services → web console and authenticated API.

Public distribution will use configurable device paths and local storage. Never expose unauthenticated receiver control to the internet. Registry locations do not establish actual transmitter locations.

## Compatibility

Linux is the primary platform, rather than a requirement to own a Raspberry Pi.

| Hardware | Compatibility status |
| --- | --- |
| Raspberry Pi 5 | Tested personal prototype |
| Raspberry Pi 4 | Candidate; not tested |
| Intel NUC / Intel or AMD mini PC | Candidate; not tested |
| Linux desktop or laptop | Candidate; not tested |
| Orange Pi / NVIDIA Jetson | Potential target; not tested |
| Linux virtual machine | Potential target; requires USB passthrough |

### Target Linux environments

- Ubuntu 24.04 LTS
- Debian 12 and 13
- Raspberry Pi OS 64-bit
- ARM64 and x86-64 architectures

These are proposed distribution targets, not a certified compatibility list. Core dependencies include Python, Whisper.cpp, Icecast, Apache, PHP, systemd and GitHub CLI. Faster x86-64 hardware may improve speech inference performance, depending on configuration.

### Portability roadmap

- Replace host-specific paths with configurable installation and storage paths.
- Implement automatic USB device detection and document receiver permissions.
- Package dependencies and provide a guided installer.
- Validate x86-64 and additional ARM64 systems, firmware compatibility and end-to-end AI integration.

ChatGPT on iOS has been verified with the personal prototype's private relay; public installation and onboarding remain unvalidated.

## Contributing

Share firmware versions, CAT protocol findings, feature requests and reproducible issues through GitHub Issues. Do not post credentials, private logs or precise home locations.

RadioIQ is independent of the receiver manufacturer.

## DX Sensitive waterfall analysis

Experimental detector and shared browser widget are now available in [dx/](dx/README.md). Features include adaptive intensity thresholds, rolling 60-second spectrum history, 4096-bin raw waterfall data and AI-readable RF candidates. Tested on the personal prototype; this is not yet a complete portable RadioIQ release.


## RadioIQ Companion — live AI relay (December 14, 2026)

The personal Raspberry Pi prototype now delivers receiver telemetry and rolling speech transcripts to an AI client through a separate private GitHub repository. Retrieval was verified in ChatGPT on iOS without an active SSH session for each refresh.

| Reception test | Frequency | Result |
| --- | --- | --- |
| Amateur voice | 3.927 MHz | Frequency and speech verified |
| Shortwave broadcast (WRMI) | 5.850 MHz | Station and speech verified |
| FM broadcast (WABE) | 90.1 MHz | Station and speech verified |
| AM broadcast | — | Not yet tested |

### Relay design

- Version 2 Companion JSON includes receiver state, station metadata when available, rolling transcripts, RF observations and source freshness.
- A boot-enabled systemd service polls at a nominal 10-second interval, publishes changed snapshots to a private repository and applies a rolling 400-write-per-hour budget and error backoff.
- The relay is read-only from the AI client's perspective; it does not provide receiver control.
- Local speech processing uses overlapping audio chunks; capture, inference, publication and retrieval introduce separate delays. A 10-second polling interval is not a guaranteed end-to-end transcription latency.
- The FM test delivered speech approximately 10.5 seconds old at the snapshot publication timestamp.

### Known limitations and privacy

- Receiver mode metadata reported LSB during the successful FM test; actual demodulation mode needs independent verification.
- RF and speech data can temporarily lag a frequency change. Consumers should match each observation to its own frequency and timestamp.
- Station identification is a metadata match, not independent confirmation of the transmitter.
- Speech recognition is imperfect; call signs and transcript content require verification.
- Git history retains prior snapshots. Keep live telemetry private, restrict access, and publish only communications appropriate for recording and redistribution. Do not commit credentials or private communications.
- Sustained relay performance and additional broadcast bands remain to be tested. This milestone documents the personal prototype, not a portable installation release.
