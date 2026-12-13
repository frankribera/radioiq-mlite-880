"""Offline WAV transcription with an explicitly supplied whisper.cpp executable and model."""
import argparse, subprocess, tempfile
from pathlib import Path
def main():
    p=argparse.ArgumentParser()
    for name in ("whisper","model","wav"):p.add_argument("--"+name,required=True)
    a=p.parse_args()
    with tempfile.TemporaryDirectory() as d:
        out=Path(d)/"transcript"
        subprocess.run([a.whisper,"-m",a.model,"-f",a.wav,"-otxt","-of",str(out)],check=True,timeout=300)
        print(out.with_suffix(".txt").read_text())
if __name__=="__main__":main()
