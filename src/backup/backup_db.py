import os
from datetime import datetime

print('Database backup started...')
    # Database settings
db_name = os.getenv("DB_NAME", "cps")
db_user = os.getenv("DB_USER", "alialghanay")
db_password = os.getenv("DB_PASSWORD", "")
db_host = os.getenv("DB_HOST", "localhost")
db_port = os.getenv("DB_PORT", "5432")

timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
backup_file = f"backup_{timestamp}.sql"

dump_command = (
    f"PGPASSWORD={db_password} pg_dump -U {db_user} -h {db_host} -p {db_port} {db_name} > {backup_file}"
)

os.system(dump_command)
print(f"Database backup created: {backup_file}")