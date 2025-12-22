"""
Legacy Payment Processor Module
Author: Dev_Team_Legacy
Date: 2023-01-15
Description: Handles user payments and legacy database sync.
"""

import os
import json
import logging
import sqlite3
import hashlib
import requests
import base64
from datetime import datetime
from typing import Dict, List, Optional, Union

# Configure Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PaymentService")

# ==============================================================================
# CONFIGURATION SECTION
# ==============================================================================

class PaymentConfig:
    """
    Configuration for the payment gateway.
    TODO: Move these to environment variables in the next sprint.
    """
    TIMEOUT_MS = 5000
    MAX_RETRIES = 3
    CURRENCY = "USD"
    
    # [VULNERABILITY 1] Hardcoded AWS Credentials (Regex should catch this)
    # The scanner should flag this as CRITICAL
    AWS_ACCESS_KEY_ID = "AKIA1234567890123456"
    AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
    
    # [VULNERABILITY 2] Hardcoded Stripe Key
    STRIPE_API_KEY = "sk_live_51Mz9JbKj8LqN2P3R4S5T6U7V8W9X0Y1Z2"
    
    # Internal endpoints
    AUDIT_LOG_URL = "http://internal-audit.local/logs"

# ==============================================================================
# DATABASE UTILITIES
# ==============================================================================

class DatabaseConnector:
    def __init__(self, db_path: str = "legacy_users.db"):
        self.db_path = db_path
        self.connection = None

    def connect(self):
        try:
            self.connection = sqlite3.connect(self.db_path)
            logger.info("Connected to database.")
        except Exception as e:
            logger.error(f"Database connection failed: {e}")

    def get_user_balance(self, user_id: str) -> float:
        """
        Retrieves current wallet balance for a user.
        """
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        
        # [VULNERABILITY 3] SQL Injection (AI should catch this)
        # Directly interpolating user_id into the query string
        query = f"SELECT balance FROM wallets WHERE user_id = '{user_id}'"
        
        logger.debug(f"Executing query: {query}")
        cursor.execute(query)
        result = cursor.fetchone()
        
        return result[0] if result else 0.0

    def update_transaction_log(self, user_id: str, amount: float, status: str):
        """
        Records the transaction status.
        """
        if not self.connection:
            self.connect()
            
        cursor = self.connection.cursor()
        timestamp = datetime.now().isoformat()
        
        # Another SQL Injection vector
        sql = "INSERT INTO transactions (user_id, amount, status, time) VALUES ('" + \
              user_id + "', " + str(amount) + ", '" + status + "', '" + timestamp + "')"
              
        cursor.execute(sql)
        self.connection.commit()

# ==============================================================================
# SECURITY UTILITIES
# ==============================================================================

def hash_password(password: str) -> str:
    """
    Hashes user passwords for storage.
    """
    # [VULNERABILITY 4] Weak Hashing Algorithm (MD5)
    # MD5 is broken and should not be used for passwords.
    return hashlib.md5(password.encode()).hexdigest()

def debug_user_session(session_token: str):
    """
    Helper to debug session issues in prod.
    """
    # [VULNERABILITY 5] PII/Secret Leak in Logs
    # Never log session tokens or raw user data
    logger.info(f"DEBUG SESSION: {session_token}")
    print(f"DEBUG: User token is {session_token}")

# ==============================================================================
# PAYMENT PROCESSING LOGIC
# ==============================================================================

class PaymentProcessor:
    def __init__(self):
        self.db = DatabaseConnector()
        self.config = PaymentConfig()

    def validate_card(self, card_number: str, cvv: str) -> bool:
        """
        Basic Luhn check for credit cards.
        """
        # Remove spaces and dashes
        cleaned = card_number.replace(" ", "").replace("-", "")
        
        if not cleaned.isdigit():
            return False
            
        # Basic length check
        if len(cleaned) < 13 or len(cleaned) > 19:
            return False
            
        return True

    def process_payment(self, user_email: str, amount: float, card_data: Dict) -> Dict:
        """
        Main logic to process a user payment.
        """
        logger.info(f"Processing payment for {user_email} amount: {amount}")
        
        # 1. Validate User Balance
        current_balance = self.db.get_user_balance(user_email) # Using email as ID for legacy reasons
        
        if current_balance + amount < 0:
            return {"status": "failed", "reason": "insufficient_funds"}

        # 2. External Gateway Call (Simulated)
        headers = {
            "Authorization": f"Bearer {self.config.STRIPE_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "amount": int(amount * 100), # Cents
            "currency": self.config.CURRENCY,
            "source": card_data.get("token"),
            "description": f"Charge for {user_email}"
        }
        
        # Simulating request
        # response = requests.post("https://api.stripe.com/v1/charges", json=payload, headers=headers)
        
        # 3. Generate Receipt HTML
        # [VULNERABILITY 6] Cross-Site Scripting (XSS)
        # User input (email) is put directly into HTML without escaping
        receipt_html = f"""
        <html>
            <body>
                <h1>Payment Successful</h1>
                <p>Thank you, <b>{user_email}</b>!</p>
                <p>Amount: ${amount}</p>
                <a href="/download?user={user_email}">Download PDF</a>
            </body>
        </html>
        """
        
        # 4. Log Success
        self.db.update_transaction_log(user_email, amount, "SUCCESS")
        
        return {
            "status": "success", 
            "transaction_id": "tx_123456789",
            "receipt_view": receipt_html
        }

# ==============================================================================
# HELPER FUNCTIONS (BOILERPLATE TO INCREASE FILE SIZE)
# ==============================================================================

def format_currency(amount: float, currency: str = "USD") -> str:
    """Helper to format display strings"""
    return f"{amount:.2f} {currency}"

def validate_email(email: str) -> bool:
    """Simple regex for email validation"""
    import re
    pattern = r"[^@]+@[^@]+\.[^@]+"
    return re.match(pattern, email) is not None

def get_timestamp() -> str:
    """Returns current UTC timestamp"""
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")

def parse_metadata(meta_str: str) -> Dict:
    """Parses legacy metadata string"""
    try:
        return json.loads(meta_str)
    except:
        return {}

def serialize_response(data: Dict) -> str:
    """Prepares response for API"""
    return json.dumps(data)

def retry_logic(func, retries=3):
    """Wrapper for retrying failed network calls"""
    for i in range(retries):
        try:
            return func()
        except Exception as e:
            logger.warning(f"Attempt {i+1} failed: {e}")
            time.sleep(1)
    return None

def archive_old_records(days: int = 365):
    """Moves old records to cold storage"""
    logger.info(f"Archiving records older than {days} days...")
    # Placeholder logic
    pass

def check_system_health():
    """Basic health check"""
    # Check Disk
    # Check Memory
    # Check DB
    return True

# ==============================================================================
# MAIN EXECUTION
# ==============================================================================

if __name__ == "__main__":
    print("Starting Legacy Payment Processor...")
    
    # Test Data
    test_user = "admin@example.com"
    test_amount = 99.99
    test_card = {"token": "tok_visa"}
    
    processor = PaymentProcessor()
    
    if validate_email(test_user):
        result = processor.process_payment(test_user, test_amount, test_card)
        print(f"Result: {result['status']}")
        
        # Debugging output (Bad practice in prod)
        debug_user_session("sess_89734892734")
    else:
        print("Invalid User")