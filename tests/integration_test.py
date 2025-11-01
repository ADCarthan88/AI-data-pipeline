# File: integration_test.py
# Location: /tests/

import unittest
import sys
import os
import json
from unittest.mock import patch, Mock

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class TestIntegration(unittest.TestCase):
    
    @patch('plugins.hooks.snowflake_hook.snowflake.connector.connect')
    @patch('openai.ChatCompletion.create')
    @patch('slack_sdk.WebClient.chat_postMessage')
    def test_full_pipeline_flow(self, mock_slack, mock_openai, mock_snowflake):
        """Test complete pipeline integration"""
        
        # Mock OpenAI response
        mock_openai.return_value = Mock(
            choices=[Mock(message=Mock(content="Data processed successfully"))]
        )
        
        # Mock Snowflake
        mock_cursor = Mock()
        mock_cursor.fetchall.return_value = [(100,)]
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_snowflake.return_value = mock_conn
        
        # Mock Slack
        mock_slack.return_value = {'ok': True}
        
        # Import and test pipeline functions
        from dags.ai_etl_pipeline import extract_data, transform_with_ai, load_to_snowflake, monitor_pipeline
        
        # Test extract
        context = {'task_instance': Mock()}
        extracted_data = extract_data(**context)
        self.assertIsNotNone(extracted_data)
        
        # Test transform
        context['task_instance'].xcom_pull.return_value = extracted_data
        transformed_data = transform_with_ai(**context)
        self.assertIsNotNone(transformed_data)
        
        # Test load
        context['task_instance'].xcom_pull.return_value = transformed_data
        load_to_snowflake(**context)
        
        # Test monitor
        monitor_pipeline(**context)
        
        # Verify calls were made
        mock_openai.assert_called()
        mock_snowflake.assert_called()

if __name__ == '__main__':
    unittest.main()