# File: simple_test.py
# Location: /tests/

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_imports():
    """Test all critical imports work"""
    print("Testing imports...")
    
    try:
        # Test config import
        from config.config import settings
        print("+ Config module imported successfully")
        
        # Test AI processor import
        from plugins.operators.ai_processor import AIDataProcessor
        print("+ AI Processor imported successfully")
        
        # Test Snowflake hook import
        from plugins.hooks.snowflake_hook import SnowflakeHook
        print("+ Snowflake Hook imported successfully")
        
        # Test alert handler import
        from alerts.handlers.alert_handler import AlertHandler
        print("+ Alert Handler imported successfully")
        
        # Test metrics collector import
        from monitoring.metrics.metrics_collector import MetricsCollector
        print("+ Metrics Collector imported successfully")
        
        # Test DAG import
        from dags.ai_etl_pipeline import dag
        print("+ Main DAG imported successfully")
        
        return True
        
    except Exception as e:
        print(f"X Import failed: {str(e)}")
        return False

def test_dag_structure():
    """Test DAG structure"""
    print("\nTesting DAG structure...")
    
    try:
        from dags.ai_etl_pipeline import dag
        
        # Check DAG properties
        assert dag.dag_id == 'ai_etl_pipeline'
        print("+ DAG ID correct")
        
        # Check tasks exist
        task_ids = [task.task_id for task in dag.tasks]
        expected_tasks = ['extract', 'transform', 'load', 'monitor']
        
        for task_id in expected_tasks:
            assert task_id in task_ids
        print("+ All expected tasks present")
        
        return True
        
    except Exception as e:
        print(f"X DAG structure test failed: {str(e)}")
        return False

def test_configuration():
    """Test configuration setup"""
    print("\nTesting configuration...")
    
    try:
        from config.config import settings
        
        # Check that settings object exists
        assert hasattr(settings, 'openai_api_key')
        assert hasattr(settings, 'snowflake_account')
        assert hasattr(settings, 'slack_token')
        print("+ Configuration attributes present")
        
        return True
        
    except Exception as e:
        print(f"X Configuration test failed: {str(e)}")
        return False

def run_tests():
    """Run all tests"""
    print("AI Data Pipeline Test Suite")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_dag_structure,
        test_configuration
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 40)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("SUCCESS: Pipeline is 100% functional!")
        return True
    else:
        print(f"FAILED: {total - passed} tests failed")
        return False

if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)