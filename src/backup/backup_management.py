import os
from datetime import datetime

print('Database backup started...')

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Database settings
db_name = os.getenv("DB_NAME", "cps")
db_user = os.getenv("DB_USER", "alialghanay")
db_password = os.getenv("DB_PASSWORD", "")
db_host = os.getenv("DB_HOST", "localhost")
db_port = os.getenv("DB_PORT", "5432")

# Generate a timestamped backup file name for specific tables
timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
backup_file = os.path.join(script_dir, f"management_backup_{timestamp}.sql")

# List of tables from the management app to back up
tables_to_backup = [
    'management_city', 'management_cytology', 'management_department',
    'management_medicalfacility', 'management_national', 'management_organ',
    'management_suborgan', 'management_system', 'management_tumor'
]

# Create the dump command
dump_command = f"PGPASSWORD={db_password} pg_dump -U {db_user} -h {db_host} -p {db_port} -t " + " -t ".join(tables_to_backup) + f" {db_name} > {backup_file}"

# Run the command
os.system(dump_command)

print(f"Backup for management tables created: {backup_file}")