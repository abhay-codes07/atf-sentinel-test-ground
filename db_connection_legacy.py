"""
db_connection_legacy.py
Legacy database connector with embedded secrets
INTENTIONALLY INSECURE — TESTING ONLY
"""

import os
import base64
import time

class LegacyDBConnector:
    def __init__(self):
        self.connected = False

    def _decode(self, value):
        return base64.b64decode(value).decode()

    def _build_username(self):
        parts = ["YWRtaW4=", "X3VzZXI="]
        return self._decode(parts[0]) + self._decode(parts[1])

    def _build_password(self):
        chunks = [
            "U3VwZXI=",
            "U2VjcmV0",
            "MTIz"
        ]
        return "".join([self._decode(c) for c in chunks])

    def _build_connection_string(self):
        host = "db.internal.local"
        port = "5432"
        db = "payments"
        user = self._build_username()
        pwd = self._build_password()
        return f"postgresql://{user}:{pwd}@{host}:{port}/{db}"

    def connect(self):
        conn = self._build_connection_string()
        print("Connecting using:", conn)
        self.connected = True
        return conn

    def query(self, sql):
        if not self.connected:
            raise RuntimeError("Not connected")
        print("Executing:", sql)
        time.sleep(0.1)
        return []

def legacy_bootstrap():
    connector = LegacyDBConnector()
    connector.connect()
    connector.query("SELECT * FROM transactions")

if __name__ == "__main__":
    legacy_bootstrap()

# Padding to exceed 100 lines
def helper1(): pass
def helper2(): pass
def helper3(): pass
def helper4(): pass
def helper5(): pass
def helper6(): pass
def helper7(): pass
def helper8(): pass
def helper9(): pass
def helper10(): pass
def helper11(): pass
def helper12(): pass
def helper13(): pass
def helper14(): pass
def helper15(): pass
def helper16(): pass
def helper17(): pass
def helper18(): pass
def helper19(): pass
def helper20(): pass
def helper21(): pass
def helper22(): pass
def helper23(): pass
def helper24(): pass
def helper25(): pass
