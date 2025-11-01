# File: alert_handler.py
# Location: /alerts/handlers/

from slack_sdk import WebClient
from config.config import settings
import structlog

logger = structlog.get_logger()

class AlertHandler:
    def __init__(self):
        self.slack_client = WebClient(token=settings.slack_token)

    def send_alert(self, message, severity="INFO"):
        try:
            self.slack_client.chat_postMessage(
                channel=settings.slack_channel,
                text=f"Alert {severity}: {message}"
            )
            logger.info("Alert sent", message=message, severity=severity)
        except Exception as e:
            logger.error("Failed to send alert", error=str(e))

    def pipeline_failure_alert(self, dag_id, task_id, error):
        message = f"Pipeline Failed: {dag_id}.{task_id} - {error}"
        self.send_alert(message, "CRITICAL")

    def data_quality_alert(self, table, issue):
        message = f"Data Quality Issue in {table}: {issue}"
        self.send_alert(message, "WARNING")