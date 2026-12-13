#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
umask 077
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
mkdir -p data
printf '%s\n' 'Dependencies installed. Configure a native CAT TCP bridge before starting.' 'See docs/SETUP.md. No system services or existing radio settings were changed.'
