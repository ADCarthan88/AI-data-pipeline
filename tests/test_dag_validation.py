# File: test_dag_validation.py
# Location: /tests/

import unittest
import sys
import os
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class TestDAGValidation(unittest.TestCase):
    
    def test_dag_import(self):
        """Test that DAG can be imported without errors"""
        try:
            from dags.ai_etl_pipeline import dag
            self.assertIsNotNone(dag)
            self.assertEqual(dag.dag_id, 'ai_etl_pipeline')
        except Exception as e:
            self.fail(f"DAG import failed: {str(e)}")
    
    def test_dag_structure(self):
        """Test DAG structure and task dependencies"""
        from dags.ai_etl_pipeline import dag
        
        # Check tasks exist
        task_ids = [task.task_id for task in dag.tasks]
        expected_tasks = ['extract', 'transform', 'load', 'monitor']
        
        for task_id in expected_tasks:
            self.assertIn(task_id, task_ids)
        
        # Check dependencies
        extract_task = dag.get_task('extract')
        transform_task = dag.get_task('transform')
        load_task = dag.get_task('load')
        monitor_task = dag.get_task('monitor')
        
        self.assertIn(transform_task, extract_task.downstream_list)
        self.assertIn(load_task, transform_task.downstream_list)
        self.assertIn(monitor_task, load_task.downstream_list)
    
    def test_dag_schedule(self):
        """Test DAG scheduling configuration"""
        from dags.ai_etl_pipeline import dag
        
        self.assertEqual(dag.schedule_interval, timedelta(hours=1))
        self.assertFalse(dag.catchup)

if __name__ == '__main__':
    unittest.main()