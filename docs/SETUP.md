# Experimental setup

Requires Python 3.10+ and an existing native MLite CAT TCP bridge. The bridge must accept semicolon-terminated native commands, not Hamlib rigctld commands. USB bridge setup is not included yet.

Clone the repository and run `bash install.sh`. Set RADIOIQ_CAT_HOST and RADIOIQ_CAT_PORT for your own trusted local bridge. Generate a secret in your shell:

```sh
umask 077
export RADIOIQ_TOKEN="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
.venv/bin/python -m uvicorn api.server:app --host 127.0.0.1 --port 8765
```

Open http://127.0.0.1:8765 on the host. Use the same secret in the console or Authorization: Bearer header. Do not expose the server directly to the internet. OpenAPI docs are at /docs. For local MCP clients, launch .venv/bin/python -m mcp_bridge.server with the same token in its environment.

This is a development scaffold, not a hardware-tested distribution. Spectrum, audio capture, transcription, automatic discovery and mapping are not implemented in this public version. No mobile ChatGPT compatibility is claimed.
