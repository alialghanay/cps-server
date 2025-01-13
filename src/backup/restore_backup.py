import os
from datetime import datetime

print('Database restore started...')

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Database settings
db_name = os.getenv("DB_NAME", "cps")
db_user = os.getenv("DB_USER", "alialghanay")
db_password = os.getenv("DB_PASSWORD", "")
db_host = os.getenv("DB_HOST", "localhost")
db_port = os.getenv("DB_PORT", "5432")

# Specify the backup file (replace with your actual backup file path)
backup_file = os.path.join(script_dir, "management_backup_20250112181833.sql")  # Example filename

# Create the restore command
restore_command = f"PGPASSWORD={db_password} psql -U {db_user} -h {db_host} -p {db_port} -d {db_name} < {backup_file}"

# Run the command
os.system(restore_command)

print(f"Database restore from {backup_file} completed successfully.")