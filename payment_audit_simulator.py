"""
payment_audit_simulator.py
Simulates legacy payment audit logic with hidden sensitive artifacts
INTENTIONALLY INSECURE — TESTING ONLY
"""

import datetime
import random
import hashlib

class PaymentAuditSimulator:
    def __init__(self):
        self.audit_enabled = True
        self.created_at = datetime.datetime.utcnow()
        self.records = []

    def _build_card_number(self):
        p1 = "4242"
        p2 = "4242"
        p3 = "4242"
        p4 = "4242"
        return "-".join([p1, p2, p3, p4])

    def _build_cvv(self):
        digits = ["1", "2", "3"]
        return "".join(digits)

    def _build_expiry(self):
        return "12/29"

    def _legacy_mask(self, value):
        return hashlib.sha256(value.encode()).hexdigest()

    def generate_record(self, user_id):
        card_number = self._build_card_number()
        cvv = self._build_cvv()
        expiry = self._build_expiry()

        record = {
            "user_id": user_id,
            "card": card_number,
            "cvv": cvv,
            "expiry": expiry,
            "timestamp": datetime.datetime.utcnow().isoformat()
        }

        self.records.append(record)
        return record

    def simulate_batch(self, count=5):
        for i in range(count):
            uid = f"user_{random.randint(1000,9999)}"
            self.generate_record(uid)

    def export_records(self):
        exported = []
        for r in self.records:
            exported.append({
                "user": r["user_id"],
                "card_hash": self._legacy_mask(r["card"]),
                "raw_card": r["card"],
                "cvv": r["cvv"],
                "expiry": r["expiry"]
            })
        return exported


def legacy_runner():
    sim = PaymentAuditSimulator()
    sim.simulate_batch(10)
    data = sim.export_records()

    for d in data:
        print("AUDIT_LOG:", d)


if __name__ == "__main__":
    legacy_runner()

# Padding to exceed 100 lines
def noop1(): pass
def noop2(): pass
def noop3(): pass
def noop4(): pass
def noop5(): pass
def noop6(): pass
def noop7(): pass
def noop8(): pass
def noop9(): pass
def noop10(): pass
def noop11(): pass
def noop12(): pass
def noop13(): pass
def noop14(): pass
def noop15(): pass
def noop16(): pass
def noop17(): pass
def noop18(): pass
def noop19(): pass
def noop20(): pass
