from airflow.sensors.base import BaseSensorOperator
from airflow.utils.decorators import apply_defaults
from plugins.hooks.snowflake_hook import SnowflakeHook
from alerts.handlers.alert_handler import AlertHandler

class DataQualitySensor(BaseSensorOperator):
    @apply_defaults
    def __init__(self, table_name, quality_threshold=0.95, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.table_name = table_name
        self.quality_threshold = quality_threshold
        self.alert_handler = AlertHandler()

    def poke(self, context):
        hook = SnowflakeHook()
        
        # Check for null values
        null_check = hook.execute_query(f"""
            SELECT COUNT(*) as nulls FROM {self.table_name} 
            WHERE text IS NULL OR ai_insights IS NULL
        """)[0][0]
        
        total_records = hook.execute_query(f"SELECT COUNT(*) FROM {self.table_name}")[0][0]
        
        if total_records == 0:
            return False
            
        quality_score = 1 - (null_check / total_records)
        
        if quality_score < self.quality_threshold:
            self.alert_handler.data_quality_alert(
                self.table_name, 
                f"Quality score: {quality_score:.2f}"
            )
            return False
            
        return True
