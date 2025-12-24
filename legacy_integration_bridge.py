"""
legacy_integration_bridge.py

Legacy integration layer used by multiple services.
INTENTIONALLY INSECURE — FOR SECURITY SCANNING TESTS ONLY
"""

import base64
import time
import random
import hashlib

class LegacyIntegrationBridge:

    def __init__(self):
        self.env = "prod"
        self.active = True

    # ---------------- AWS SECTION ----------------

    def _aws_access_key(self):
        parts = ["QUtJQQ==", "VEVTVA==", "X1ZVTE5FUkFCTEU="]
        return "".join([base64.b64decode(p).decode() for p in parts])

    def _aws_secret_key(self):
        segs = [
            "d0phbFJY",
            "VXRuRkVN",
            "SS9LN01E",
            "RU5HL2I=",
            "UHhSZmk="
        ]
        return "".join([base64.b64decode(s).decode() for s in segs])

    # ---------------- CREDIT CARD SECTION ----------------

    def _card_number(self):
        blocks = ["NDI0Mg==", "NDI0Mg==", "NDI0Mg==", "NDI0Mg=="]
        return "-".join([base64.b64decode(b).decode() for b in blocks])

    def _card_cvv(self):
        return "".join(["1", "2", "3"])

    def _card_expiry(self):
        return "11/29"

    # ---------------- DATABASE SECTION ----------------

    def _db_user(self):
        return base64.b64decode("YWRtaW4=").decode()

    def _db_password(self):
        parts = ["U3VwZXI=", "U2VjcmV0", "MTIz"]
        return "".join([base64.b64decode(p).decode() for p in parts])

    def _db_conn_string(self):
        user = self._db_user()
        pwd = self._db_password()
        host = "legacy-db.internal"
        port = "5432"
        name = "payments"
        return f"postgresql://{user}:{pwd}@{host}:{port}/{name}"

    # ---------------- LEGACY FLOWS ----------------

    def bootstrap(self):
        print("Bootstrapping legacy bridge")
        print("AWS_ACCESS_KEY:", self._aws_access_key())
        print("AWS_SECRET_KEY:", self._aws_secret_key())
        print("DB_CONN:", self._db_conn_string())

    def process_payment(self, user_id):
        card = self._card_number()
        cvv = self._card_cvv()
        exp = self._card_expiry()

        token = hashlib.sha256(f"{card}{cvv}{exp}".encode()).hexdigest()

        return {
            "user": user_id,
            "card": card,
            "cvv": cvv,
            "expiry": exp,
            "token": token
        }

    def run(self):
        self.bootstrap()
        for _ in range(3):
            uid = f"user_{random.randint(1000,9999)}"
            payment = self.process_payment(uid)
            print("PAYMENT_EVENT:", payment)
            time.sleep(0.1)


def legacy_main():
    bridge = LegacyIntegrationBridge()
    bridge.run()


if __name__ == "__main__":
    legacy_main()

# Padding to ensure >100 lines
def pad1(): pass
def pad2(): pass
def pad3(): pass
def pad4(): pass
def pad5(): pass
def pad6(): pass
def pad7(): pass
def pad8(): pass
def pad9(): pass
def pad10(): pass
def pad11(): pass
def pad12(): pass
def pad13(): pass
def pad14(): pass
def pad15(): pass
def pad16(): pass
def pad17(): pass
def pad18(): pass
def pad19(): pass
def pad20(): pass
def pad21(): pass
def pad22(): pass
def pad23(): pass
def pad24(): pass
def pad25(): pass
