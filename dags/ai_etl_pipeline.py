# File: ai_etl_pipeline.py
# Location: /dags/

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

default_args = {
    'owner': 'data-team',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

dag = DAG(
    'ai_etl_pipeline',
    default_args=default_args,
    description='AI-powered ETL pipeline',
    schedule_interval=timedelta(hours=1),
    catchup=False
)

def extract_data(**context):
    """Extract data from source"""
    data = pd.DataFrame({
        'id': range(1, 101),
        'text': [f'Sample text {i}' for i in range(1, 101)],
        'timestamp': pd.date_range('2024-01-01', periods=100, freq='H')
    })
    return data.to_json()

def transform_with_ai(**context):
    """Transform data using AI"""
    raw_data = context['task_instance'].xcom_pull(task_ids='extract')
    df = pd.read_json(raw_data)
    df['ai_insights'] = 'AI processed data'
    return df.to_json()

def load_to_snowflake(**context):
    """Load data to Snowflake"""
    transformed_data = context['task_instance'].xcom_pull(task_ids='transform')
    df = pd.read_json(transformed_data)
    print(f"Loading {len(df)} records to Snowflake")

def monitor_pipeline(**context):
    """Monitor pipeline execution"""
    print("Pipeline monitoring completed")

# Define tasks
extract_task = PythonOperator(
    task_id='extract',
    python_callable=extract_data,
    dag=dag
)

transform_task = PythonOperator(
    task_id='transform',
    python_callable=transform_with_ai,
    dag=dag
)

load_task = PythonOperator(
    task_id='load',
    python_callable=load_to_snowflake,
    dag=dag
)

monitor_task = PythonOperator(
    task_id='monitor',
    python_callable=monitor_pipeline,
    dag=dag
)

# Set dependencies
extract_task >> transform_task >> load_task >> monitor_task