# Experimental extensions

USB: install `requirements-usb.txt`, then run `python -m cat.usb_bridge --device YOUR_DEVICE --baud YOUR_CONFIRMED_BAUD`. Stop any competing serial owner first. Baud and device must be confirmed for your firmware. This bridge is loopback-only and not hardware tested.

Offline transcription: `python -m audio.transcribe --whisper PATH_TO_WHISPER_CLI --model PATH_TO_MODEL --wav PATH_TO_WAV`. Install whisper.cpp separately. This does not capture or stream live audio.

`intelligence.observations` extracts provisional callsign candidates and relative spectral peaks from supplied data. It does not acquire IQ samples, resolve locations or verify callsigns. Live waterfall, mapping and automated discovery integration remain pending.
