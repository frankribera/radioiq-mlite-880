"""Local stdio MCP adapter. Credentials remain in environment."""
import os, json, urllib.request
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("RadioIQ")
def call(path, body=None):
    req = urllib.request.Request("http://127.0.0.1:8765/v1/"+path,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization":"Bearer "+os.environ["RADIOIQ_TOKEN"],"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=15) as r:
        return json.load(r)
@mcp.tool()
def receiver_status():
    """Read current receiver frequency and last commanded mode."""
    return call("status")
@mcp.tool()
def tune_receiver(frequency_hz:int, mode:str):
    """Set receiver frequency in Hz and AM, USB or LSB mode."""
    return call("tune",{"frequency_hz":frequency_hz,"mode":mode})
@mcp.tool()
def listening_history():
    """Read latest manual listening log entries."""
    return call("logs")
@mcp.tool()
def save_log(frequency_hz:int, mode:str, note:str):
    """Save a manual listening observation."""
    return call("logs",{"frequency_hz":frequency_hz,"mode":mode,"note":note})
if __name__=="__main__":
    mcp.run()
