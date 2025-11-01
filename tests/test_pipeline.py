# File: test_pipeline.py
# Location: /tests/

import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from unittest.mock import Mock, patch, MagicMock
import pandas as pd
import json

class TestAIPipeline(unittest.TestCase):
    
    def setUp(self):
        """Setup test environment"""
        self.test_data = pd.DataFrame({
            'id': [1, 2, 3],
            'text': ['test1', 'test2', 'test3'],
            'timestamp': pd.date_range('2024-01-01', periods=3, freq='H')
        })
    
    @patch('openai.ChatCompletion.create')
    def test_ai_processor(self, mock_openai):
        """Test AI data processor"""
        mock_openai.return_value = Mock(
            choices=[Mock(message=Mock(content="AI processed data successfully"))]
        )
        
        from plugins.operators.ai_processor import AIDataProcessor
        
        processor = AIDataProcessor(
            input_data=self.test_data.to_string(),
            processing_prompt="Test prompt",
            task_id='test_ai'
        )
        
        result = processor.execute({})
        self.assertEqual(result, "AI processed data successfully")
        mock_openai.assert_called_once()
    
    @patch('snowflake.connector.connect')
    def test_snowflake_hook(self, mock_connect):
        """Test Snowflake connection and operations"""
        mock_cursor = Mock()
        mock_cursor.fetchall.return_value = [(100,)]
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        from plugins.hooks.snowflake_hook import SnowflakeHook
        
        hook = SnowflakeHook()
        result = hook.execute_query("SELECT COUNT(*) FROM test_table")
        
        self.assertEqual(result, [(100,)])
        mock_cursor.execute.assert_called_once()
    
    @patch('slack_sdk.WebClient.chat_postMessage')
    def test_alert_handler(self, mock_slack):
        """Test alert system"""
        mock_slack.return_value = {'ok': True}
        
        from alerts.handlers.alert_handler import AlertHandler
        
        alert_handler = AlertHandler()
        alert_handler.send_alert("Test alert", "INFO")
        
        mock_slack.assert_called_once()
    
    def test_metrics_collector(self):
        """Test metrics collection"""
        from monitoring.metrics.metrics_collector import MetricsCollector
        
        collector = MetricsCollector()
        # Test that metrics methods don't raise exceptions
        collector.record_pipeline_run('test_dag', 'success')
        collector.update_data_quality('test_table', 0.95)
        collector.record_processed_records('test_table', 100)
        
        self.assertTrue(True)  # If no exceptions, test passes

if __name__ == '__main__':
    unittest.main()