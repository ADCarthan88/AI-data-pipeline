from airflow import BaseOperator
from airflow.utils.decorators import apply_defaults
from openai import OpenAI
import pandas as pd
from config.config import settings

class AIDataProcessor(BaseOperator):
    @apply_defaults
    def __init__(self, input_data, processing_prompt, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.input_data = input_data
        self.processing_prompt = processing_prompt
        self.client = OpenAI(api_key=settings.openai_api_key)

    def execute(self, context):
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a data processing assistant."},
                {"role": "user", "content": f"{self.processing_prompt}\n\nData: {self.input_data}"}
            ],
            max_tokens=1000
        )
        return response.choices[0].message.content