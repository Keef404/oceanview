import os
import datetime

DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = os.environ.get('DB_USER', 'root')
DB_PASSWORD = os.environ.get('DB_PASSWORD', '')
DB_NAME = os.environ.get('DB_NAME', 'oceanview')
BACKUP_FOLDER = 'backups'

MYSQLDUMP_PATH = os.environ.get('MYSQLDUMP_PATH', 'mysqldump')

def create_backup():
    if not os.path.exists(BACKUP_FOLDER):
        os.makedirs(BACKUP_FOLDER)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(BACKUP_FOLDER, f"backup_{timestamp}.sql")

    command = f'"{MYSQLDUMP_PATH}" -h {DB_HOST} -u {DB_USER} -p{DB_PASSWORD} {DB_NAME} > "{filename}"'

    try:
        exit_code = os.system(command)
        if exit_code == 0 and os.path.exists(filename) and os.path.getsize(filename) > 0:
            return True
        return False
    except:
        return False