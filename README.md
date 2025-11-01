# AI-Powered Data Pipeline

A production-ready, automated ETL pipeline leveraging AI for intelligent data processing, with real-time monitoring and alerting capabilities.

## 🚀 Features

- **AI-Powered Processing**: OpenAI GPT-4 integration for intelligent data transformation
- **Automated ETL**: Apache Airflow orchestration with scheduled workflows
- **Cloud Data Warehouse**: Snowflake integration for scalable data storage
- **Real-time Monitoring**: Prometheus metrics collection and visualization
- **Smart Alerting**: Slack notifications for pipeline failures and data quality issues
- **Containerized Deployment**: Docker support for easy deployment
- **Data Quality Sensors**: Automated data validation and quality checks

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────┐    ┌─────────────────┐
│   Data Sources  │───▶│  AI Pipeline │───▶│   Snowflake     │
└─────────────────┘    └──────────────┘    └─────────────────┘
                              │
                              ▼
┌─────────────────┐    ┌──────────────┐    ┌─────────────────┐
│ Slack Alerts    │◀───│  Monitoring  │───▶│  Prometheus     │
└─────────────────┘    └──────────────┘    └─────────────────┘
```

## 📋 Prerequisites

- Python 3.8+
- Docker (optional)
- OpenAI API Key
- Snowflake Account
- Slack Workspace (for alerts)

## ⚡ Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/ADCarthan88/AI-data-pipeline.git
cd AI-data-pipeline
```

### 2. Environment Setup
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your credentials
OPENAI_API_KEY=your_openai_api_key
SNOWFLAKE_ACCOUNT=your_account.region
SNOWFLAKE_USER=your_username
SNOWFLAKE_PASSWORD=your_password
# ... (see .env for all variables)
```

### 3. Install & Initialize
```bash
# Install dependencies
pip install -r requirements.txt

# Setup environment
python setup.py
```

### 4. Start Pipeline
```bash
# Start Airflow webserver
airflow webserver --port 8080

# Start scheduler (in new terminal)
airflow scheduler
```

### 5. Access Dashboard
- **Airflow UI**: http://localhost:8080 (admin/admin)
- **Metrics**: http://localhost:8000/metrics

## 🐳 Docker Deployment

```bash
# Build and start services
docker-compose up -d

# View logs
docker-compose logs -f
```

## 📊 Pipeline Components

### ETL Workflow
1. **Extract**: Data ingestion from various sources
2. **Transform**: AI-powered data processing using OpenAI GPT-4
3. **Load**: Optimized loading to Snowflake data warehouse
4. **Monitor**: Real-time quality checks and performance monitoring

### Key Files
```
├── dags/
│   └── ai_etl_pipeline.py          # Main ETL workflow
├── plugins/
│   ├── operators/
│   │   └── ai_processor.py         # AI data processing
│   └── hooks/
│       └── snowflake_hook.py       # Snowflake integration
├── alerts/
│   └── handlers/
│       └── alert_handler.py        # Slack notifications
├── monitoring/
│   └── metrics/
│       └── metrics_collector.py    # Prometheus metrics
└── config/
    └── config.py                   # Configuration management
```

## 🔧 Configuration

### Environment Variables
| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for AI processing | ✅ |
| `SNOWFLAKE_ACCOUNT` | Snowflake account identifier | ✅ |
| `SNOWFLAKE_USER` | Snowflake username | ✅ |
| `SNOWFLAKE_PASSWORD` | Snowflake password | ✅ |
| `SLACK_TOKEN` | Slack bot token for alerts | ✅ |
| `SLACK_CHANNEL` | Slack channel for notifications | ✅ |

### Pipeline Schedule
- **Default**: Runs every hour
- **Configurable**: Modify `schedule_interval` in DAG file

## 📈 Monitoring & Alerts

### Metrics Collected
- Pipeline execution status and duration
- Data quality scores
- Records processed count
- Error rates and failure notifications

### Alert Types
- **Pipeline Failures**: Immediate Slack notifications
- **Data Quality Issues**: Automated quality threshold alerts
- **Performance Degradation**: Monitoring-based alerts

## 🧪 Testing

```bash
# Run validation tests
python tests/final_validation.py

# Run mock functionality tests
python tests/mock_test.py
```

## 🔒 Security Best Practices

- Environment-based configuration management
- Secrets stored in `.env` file (not committed)
- Role-based access control in Airflow
- Encrypted connections to external services

## 📚 API Documentation

### AI Processor
```python
from plugins.operators.ai_processor import AIDataProcessor

processor = AIDataProcessor(
    input_data=your_data,
    processing_prompt="Your AI prompt",
    task_id="ai_transform"
)
```

### Snowflake Hook
```python
from plugins.hooks.snowflake_hook import SnowflakeHook

hook = SnowflakeHook()
results = hook.execute_query("SELECT * FROM your_table")
```

## 🚨 Troubleshooting

### Common Issues
1. **Airflow Connection Errors**: Check database configuration
2. **OpenAI API Limits**: Verify API key and usage limits
3. **Snowflake Authentication**: Confirm credentials and permissions
4. **Slack Notifications**: Validate bot token and channel access

### Logs Location
- Airflow logs: `./logs/`
- Application logs: Check Airflow task logs in UI

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋‍♂️ Support

For support and questions:
- Create an issue in this repository
- Contact: [Your Contact Information]

## 🎯 Roadmap

- [ ] Real-time streaming data support
- [ ] Additional AI model integrations
- [ ] Advanced data quality rules engine
- [ ] Multi-cloud deployment support
- [ ] Enhanced visualization dashboards

---

**Built with ❤️ for intelligent data processing**