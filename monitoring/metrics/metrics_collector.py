# File: metrics_collector.py
# Location: /monitoring/metrics/

from prometheus_client import Counter, Histogram, Gauge, start_http_server
import time

# Metrics
pipeline_runs = Counter('pipeline_runs_total', 'Total pipeline runs', ['dag_id', 'status'])
pipeline_duration = Histogram('pipeline_duration_seconds', 'Pipeline duration', ['dag_id'])
data_quality_score = Gauge('data_quality_score', 'Data quality score', ['table'])
records_processed = Counter('records_processed_total', 'Records processed', ['table'])

class MetricsCollector:
    def __init__(self):
        try:
            start_http_server(8000)
        except:
            pass  # Server might already be running

    def record_pipeline_run(self, dag_id, status):
        pipeline_runs.labels(dag_id=dag_id, status=status).inc()

    def record_pipeline_duration(self, dag_id, duration):
        pipeline_duration.labels(dag_id=dag_id).observe(duration)

    def update_data_quality(self, table, score):
        data_quality_score.labels(table=table).set(score)

    def record_processed_records(self, table, count):
        records_processed.labels(table=table).inc(count)