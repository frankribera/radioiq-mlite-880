# RadioIQ for MLite-880

**Your radio. Your AI. Connected.**

An independent community project by Frank Ribera for the MLite-880 SDR receiver on Raspberry Pi and Linux.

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

Raspberry Pi and Linux are initial targets. Firmware compatibility, installation instructions and AI client support will be documented after testing. Mobile ChatGPT compatibility is not yet validated for public distribution.

## Contributing

Share firmware versions, CAT protocol findings, feature requests and reproducible issues through GitHub Issues. Do not post credentials, private logs or precise home locations.

RadioIQ is independent of the receiver manufacturer.

## DX Sensitive waterfall analysis

Experimental detector and shared browser widget are now available in [dx/](dx/README.md). Features include adaptive intensity thresholds, rolling 60-second spectrum history, 4096-bin raw waterfall data and AI-readable RF candidates. Tested on the personal prototype; this is not yet a complete portable RadioIQ release.
