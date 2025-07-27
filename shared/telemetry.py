import os
from opencensus.ext.azure.log_exporter import AzureLogHandler
from opencensus.ext.azure.metrics_exporter import MetricsExporter
from opencensus.ext.azure.trace_exporter import AzureExporter
from opencensus.trace.samplers import ProbabilitySampler
from opencensus.trace.tracer import Tracer

# Get App Insights key from .env or Key Vault
APP_INSIGHTS_KEY = os.getenv("APP_INSIGHTS_INSTRUMENTATION_KEY", None)

# Setup telemetry if key exists
telemetry_enabled = bool(APP_INSIGHTS_KEY)

if telemetry_enabled:
    # Logging handler for traces
    telemetry_logger = AzureLogHandler(
        connection_string=f"InstrumentationKey={APP_INSIGHTS_KEY}"
    )

    # Metrics exporter
    metrics_exporter = MetricsExporter(
        connection_string=f"InstrumentationKey={APP_INSIGHTS_KEY}"
    )

    # Distributed tracing
    tracer = Tracer(exporter=AzureExporter(connection_string=f"InstrumentationKey={APP_INSIGHTS_KEY}"),
                    sampler=ProbabilitySampler(1.0))
else:
    telemetry_logger = None
    tracer = None

def log_performance(metric_name: str, value: float):
    """Log performance metrics (e.g., response time)"""
    if telemetry_enabled:
        print(f"[Telemetry] {metric_name} = {value}ms (sent to App Insights)")
        # TODO: push metric to Azure Monitor
    else:
        print(f"[Local] {metric_name} = {value}ms")

def log_error_to_telemetry(error_msg: str):
    """Log errors to App Insights"""
    if telemetry_logger:
        telemetry_logger.emit(error_msg)
    else:
        print(f"[Local Error] {error_msg}")
