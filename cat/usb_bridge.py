"""Local native CAT TCP-to-serial bridge; experimental."""
import argparse, socketserver, threading
import serial
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--device",required=True)
    p.add_argument("--baud",required=True,type=int)
    p.add_argument("--port",type=int,default=4532)
    a=p.parse_args()
    lock=threading.Lock()
    with serial.Serial(a.device,a.baud,timeout=2,write_timeout=2,exclusive=True) as radio:
        class Handler(socketserver.StreamRequestHandler):
            def handle(self):
                self.connection.settimeout(5)
                buf=b""
                while True:
                    b=self.rfile.read(1)
                    if not b:return
                    buf+=b
                    if len(buf)>64:return
                    if b!=b";":continue
                    import re
                    if not re.fullmatch(rb"(FA(?:[0-9]{11})?|MD[124]);",buf):return
                    with lock:
                        radio.reset_input_buffer()
                        radio.write(buf)
                        reply=radio.read_until(b";",4096)
                    if not reply.endswith(b";"):return
                    self.wfile.write(reply)
                    buf=b""
        with socketserver.ThreadingTCPServer(("127.0.0.1",a.port),Handler) as server:
            server.serve_forever()
if __name__=="__main__":main()
