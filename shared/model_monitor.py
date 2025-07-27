import time
import requests
import os

TEAMS_WEBHOOK_URL = os.getenv("TEAMS_ALERT_WEBHOOK", None)

class ModelPerformanceMonitor:
    def __init__(self, alert_latency_threshold=3000, alert_failure_threshold=10):
        self.total_requests = 0
        self.failed_requests = 0
        self.latency_records = []
        self.alert_latency_threshold = alert_latency_threshold
        self.alert_failure_threshold = alert_failure_threshold

    def record_response(self, latency: float, success: bool = True):
        """Track model response latency & failures"""
        self.total_requests += 1
        if not success:
            self.failed_requests += 1
        self.latency_records.append(latency)

    def average_latency(self):
        return sum(self.latency_records) / len(self.latency_records) if self.latency_records else 0

    def failure_rate(self):
        return (self.failed_requests / self.total_requests) * 100 if self.total_requests else 0

    def health_status(self):
        avg_latency = self.average_latency()
        fail_rate = self.failure_rate()
        status_msg = f"📊 Model Health: Avg Latency={avg_latency:.2f}ms | Failure Rate={fail_rate:.2f}%"

        print(status_msg)

        # Check thresholds
        if avg_latency > self.alert_latency_threshold or fail_rate > self.alert_failure_threshold:
            alert_msg = f"🚨 ALERT: Model performance degraded!\n{status_msg}"
            self.send_teams_alert(alert_msg)
            return alert_msg
        
        return "✅ Model performance OK"

    def send_teams_alert(self, message: str):
        """Send alert to Microsoft Teams via webhook"""
        if TEAMS_WEBHOOK_URL:
            payload = {
                "text": f"**Crystal/Cynthia Alert**\n{message}"
            }
            try:
                requests.post(TEAMS_WEBHOOK_URL, json=payload)
                print("✅ Teams alert sent!")
            except Exception as e:
                print(f"⚠️ Failed to send Teams alert: {e}")
        else:
            print("⚠️ No TEAMS_ALERT_WEBHOOK set. Skipping Teams alert.")

if __name__ == "__main__":
    monitor = ModelPerformanceMonitor()
    monitor.record_response(3500, success=False)  # Slow + fail
    print(monitor.health_status())  # should trigger Teams alert