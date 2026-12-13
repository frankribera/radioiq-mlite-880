"""Native MLite CAT over a configured TCP bridge; experimental public port."""
import socket
import re
import threading
import time

MODES = {'LSB': 1, 'USB': 2, 'AM': 4}

class CAT:
    def __init__(self, host='127.0.0.1', port=4532):
        self.host, self.port = host, port
        self.lock = threading.RLock()
        self.commanded_mode = None

    def exchange(self, command):
        with self.lock, socket.create_connection((self.host, self.port), timeout=2) as s:
            s.settimeout(2)
            s.sendall(command.encode('ascii'))
            reply = b''
            while b';' not in reply:
                chunk = s.recv(256)
                if not chunk:
                    raise ConnectionError('CAT disconnected')
                reply += chunk
                if len(reply) > 4096:
                    raise ValueError('Oversized CAT reply')
            return reply.split(b';', 1)[0] + b';'

    @staticmethod
    def parse_frequency(reply):
        match = re.fullmatch(rb'FA(\d+);', reply)
        if not match:
            raise ValueError('Invalid frequency response')
        return int(match.group(1))

    def frequency(self):
        return self.parse_frequency(self.exchange('FA;'))

    def tune(self, hz, mode):
        if type(hz) is not int or not 100000 <= hz <= 2000000000 or mode not in MODES:
            raise ValueError('Invalid frequency or mode')
        with self.lock:
            reply = self.exchange(f'MD{MODES[mode]};')
            if reply in (b'?;', b';'):
                raise ValueError('Mode command rejected')
            self.commanded_mode = mode
            time.sleep(.30)
            actual = self.parse_frequency(self.exchange(f'FA{hz:011d};'))
            time.sleep(.08)
            verified = self.frequency()
            return {'requested_hz': hz, 'frequency_hz': verified, 'accepted': actual == hz == verified, 'commanded_mode': mode, 'mode_verified': False}
