import time
import requests
import os

# Get Teams webhook (if available)
TEAMS_WEBHOOK_URL = os.getenv("TEAMS_ALERT_WEBHOOK", None)

class ModelPerformanceMonitor:
    def __init__(self, alert_latency_threshold=3000, alert_failure_threshold=10):
        """
        :param alert_latency_threshold: ms threshold to trigger alert
        :param alert_failure_threshold: % failure rate to trigger alert
        """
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
        """Calculate average latency in ms"""
        return sum(self.latency_records) / len(self.latency_records) if self.latency_records else 0

    def failure_rate(self):
        """Calculate failure rate in %"""
        return (self.failed_requests / self.total_requests) * 100 if self.total_requests else 0

    def health_status(self):
        """
        Check model performance health.
        If latency > threshold OR failure rate > threshold → send alert.
        """
        avg_latency = self.average_latency()
        fail_rate = self.failure_rate()
        status_msg = f"📊 Model Health: Avg Latency={avg_latency:.2f}ms | Failure Rate={fail_rate:.2f}%"

        print(status_msg)

        # Trigger alert if thresholds breached
        if avg_latency > self.alert_latency_threshold or fail_rate > self.alert_failure_threshold:
            alert_msg = f"🚨 ALERT: Model performance degraded!\n{status_msg}"
            self.send_teams_alert(alert_msg)
            return alert_msg
        
        return "✅ Model performance OK"

    def send_teams_alert(self, message: str):
        """
        Send alert to Microsoft Teams via webhook.
        Falls back to mock print if no webhook is set.
        """
        if TEAMS_WEBHOOK_URL:
            payload = {"text": f"**Crystal/Cynthia Alert**\n{message}"}
            try:
                resp = requests.post(TEAMS_WEBHOOK_URL, json=payload, timeout=5)
                if resp.status_code == 200:
                    print("✅ Teams alert sent successfully!")
                else:
                    print(f"⚠️ Teams webhook responded with {resp.status_code}: {resp.text}")
            except Exception as e:
                print(f"⚠️ Failed to send Teams alert: {e}")
        else:
            # Local Mock Mode
            print("🚨 [MOCK ALERT] No TEAMS_ALERT_WEBHOOK set. This is a simulated alert:")
            print(message)

if __name__ == "__main__":
    # Local test
    monitor = ModelPerformanceMonitor()
    
    # Simulate a few requests
    monitor.record_response(1200, success=True)    # Normal
    monitor.record_response(3500, success=False)   # Slow + fail
    monitor.record_response(4100, success=False)   # Very slow + fail
    
    print(monitor.health_status())  # should trigger Teams alert OR mock alert
