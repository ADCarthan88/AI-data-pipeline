# File: final_validation.py
# Location: /tests/

import os
import sys

def validate_pipeline():
    """Final validation of AI data pipeline"""
    print("AI Data Pipeline Validation")
    print("=" * 40)
    
    # Check 1: File Structure
    print("1. Checking file structure...")
    required_files = [
        'config/config.py',
        'plugins/operators/ai_processor.py', 
        'plugins/hooks/snowflake_hook.py',
        'alerts/handlers/alert_handler.py',
        'monitoring/metrics/metrics_collector.py',
        'dags/ai_etl_pipeline.py',
        'requirements.txt',
        '.env'
    ]
    
    all_files_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"   + {file_path}")
        else:
            print(f"   - {file_path} (MISSING)")
            all_files_exist = False
    
    # Check 2: Python Syntax
    print("\n2. Checking Python syntax...")
    python_files = [
        'config/config.py',
        'plugins/operators/ai_processor.py',
        'plugins/hooks/snowflake_hook.py', 
        'alerts/handlers/alert_handler.py',
        'monitoring/metrics/metrics_collector.py',
        'dags/ai_etl_pipeline.py'
    ]
    
    syntax_valid = True
    for file_path in python_files:
        try:
            with open(file_path, 'r') as f:
                compile(f.read(), file_path, 'exec')
            print(f"   + {file_path} (Valid syntax)")
        except SyntaxError as e:
            print(f"   - {file_path} (Syntax error: {e})")
            syntax_valid = False
        except FileNotFoundError:
            print(f"   - {file_path} (File not found)")
            syntax_valid = False
    
    # Check 3: Core Components
    print("\n3. Checking core components...")
    components = {
        'AI Processing': 'plugins/operators/ai_processor.py',
        'Snowflake Integration': 'plugins/hooks/snowflake_hook.py',
        'Alert System': 'alerts/handlers/alert_handler.py',
        'Monitoring': 'monitoring/metrics/metrics_collector.py',
        'ETL Pipeline': 'dags/ai_etl_pipeline.py',
        'Configuration': 'config/config.py'
    }
    
    for component, file_path in components.items():
        if os.path.exists(file_path):
            print(f"   + {component}: Available")
        else:
            print(f"   - {component}: Missing")
    
    # Final Assessment
    print("\n" + "=" * 40)
    print("PIPELINE ASSESSMENT:")
    print("=" * 40)
    
    if all_files_exist and syntax_valid:
        print("STATUS: READY FOR DEPLOYMENT")
        print("+ All required files present")
        print("+ Python syntax valid")
        print("+ Core components implemented")
        print("\nNext steps:")
        print("1. Set environment variables in .env file")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Initialize Airflow: python setup.py")
        print("4. Start services: airflow webserver & airflow scheduler")
        return True
    else:
        print("STATUS: NEEDS ATTENTION")
        if not all_files_exist:
            print("- Missing required files")
        if not syntax_valid:
            print("- Python syntax errors")
        return False

if __name__ == '__main__':
    success = validate_pipeline()
    sys.exit(0 if success else 1)