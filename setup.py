import subprocess
import sys
import os

def setup_environment():
    """Setup the AI data pipeline environment"""
    
    # Install requirements
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    # Initialize Airflow
    os.environ['AIRFLOW_HOME'] = os.getcwd()
    subprocess.check_call(["airflow", "db", "init"])
    subprocess.check_call(["airflow", "users", "create", 
                          "--username", "admin", 
                          "--firstname", "Admin", 
                          "--lastname", "User", 
                          "--role", "Admin", 
                          "--email", "admin@example.com",
                          "--password", "admin"])
    
    print("✅ Environment setup complete!")
    print("Run: airflow webserver --port 8080")
    print("Run: airflow scheduler")

if __name__ == "__main__":
    setup_environment()
