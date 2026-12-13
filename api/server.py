import os, secrets, sqlite3, time
from pathlib import Path
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, StrictInt
from typing import Literal
from cat.client import CAT

token = os.environ.get("RADIOIQ_TOKEN", "")
if len(token) < 32:
    raise RuntimeError("Set RADIOIQ_TOKEN to a random secret of at least 32 characters")
radio = CAT(os.environ.get("RADIOIQ_CAT_HOST", "127.0.0.1"), int(os.environ.get("RADIOIQ_CAT_PORT", "4532")))
db = Path(os.environ.get("RADIOIQ_DB", "data/radioiq.sqlite"))
db.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
def connect():
    c = sqlite3.connect(db)
    c.execute("CREATE TABLE IF NOT EXISTS log (ts REAL, hz INTEGER, mode TEXT, note TEXT)")
    return c
def authorize(auth: HTTPAuthorizationCredentials = Depends(HTTPBearer())):
    if not secrets.compare_digest(auth.credentials, token):
        raise HTTPException(403, "Invalid credential")
app = FastAPI(title="RadioIQ for MLite-880", version="0.1.0-dev")
class Tune(BaseModel):
    frequency_hz: StrictInt
    mode: Literal["AM","USB","LSB"]
class Note(Tune):
    note: str = ""
@app.get("/", response_class=HTMLResponse)
def console():
    return (Path(__file__).resolve().parents[1] / "web/index.html").read_text()
@app.get("/v1/status", dependencies=[Depends(authorize)])
def status():
    try:
        with radio.lock:
            return {"frequency_hz": radio.frequency(), "commanded_mode": radio.commanded_mode, "mode_verified": False}
    except Exception:
        raise HTTPException(503, "Receiver unavailable")
@app.post("/v1/tune", dependencies=[Depends(authorize)])
def tune(body: Tune):
    if not 100000 <= body.frequency_hz <= 2000000000:
        raise HTTPException(422, "Frequency out of range")
    try:
        return radio.tune(body.frequency_hz, body.mode)
    except Exception:
        raise HTTPException(503, "CAT transaction failed; receiver state may have changed")
@app.post("/v1/logs", dependencies=[Depends(authorize)])
def save(body: Note):
    if not 100000 <= body.frequency_hz <= 2000000000 or len(body.note)>2000:
        raise HTTPException(422, "Invalid log")
    with connect() as c:
        c.execute("INSERT INTO log VALUES (?,?,?,?)",(time.time(),body.frequency_hz,body.mode,body.note))
    return {"saved":True}
@app.get("/v1/logs", dependencies=[Depends(authorize)])
def logs():
    with connect() as c:
        return [{"timestamp":r[0],"frequency_hz":r[1],"mode":r[2],"note":r[3]} for r in c.execute("SELECT * FROM log ORDER BY ts DESC LIMIT 100")]
