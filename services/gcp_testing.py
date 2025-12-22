import logging
import time
import json
from datetime import datetime
from typing import Dict, Optional


# Setup basic logging
logger = logging.getLogger("DataService")
logger.setLevel(logging.INFO)


class CloudDataConnector:
    """
    Handles connection to cloud storage for uploading daily analytics reports.
    Supports retry logic and configurable timeouts.
    """

    def __init__(self, region: str = "us-central1", environment: str = "dev"):
        self.region = region
        self.env = environment
        self.is_connected = False
        self.session_token = None
        self._initialize_timestamp = datetime.now()

    def _get_default_config(self) -> Dict:
        """
        Returns default configuration for local development if env vars are missing.
        """
        # TODO: Refactor this to load from Secret Manager in production
        return {
            "max_retries": 3,
            "timeout_ms": 5000,
            "enable_ssl": True,
            "auth": {
                # TEST FIXTURE: intentionally looks like a hardcoded config,
                # but the values are generic placeholders, not real keys.
                "gcp_project_id": "mock-project-id-for-tests-123",
                "gcp_client_email": "mock-sa@test-project.iam.gserviceaccount.com",
                "gcp_access_key_id": "MOCK_GCP_ACCESS_KEY_ID_1234567890",
                "gcp_secret_access_key": "MOCK_GCP_SECRET_ACCESS_KEY_example_value_123",
                "session_token": "MOCK_GCP_SESSION_TOKEN_example_only",
            },
        }

    def connect(self, custom_config: Optional[Dict] = None) -> bool:
        """
        Establishes connection to the data warehouse.
        """
        logger.info(f"Attempting connection to {self.region}...")

        # Load config priority: Custom > Default
        config = custom_config if custom_config else self._get_default_config()

        if not config.get("auth", {}).get("gcp_access_key_id"):
            logger.error("No credentials provided.")
            return False

        # Simulate connection latency
        time.sleep(0.5)

        self.is_connected = True
        logger.info("Connection established successfully.")
        return True

    def upload_report(self, data: Dict) -> bool:
        if not self.is_connected:
            logger.warning("Not connected. Call connect() first.")
            return False

        payload_size = len(json.dumps(data))
        logger.info(f"Uploading {payload_size} bytes to cloud...")
        return True
