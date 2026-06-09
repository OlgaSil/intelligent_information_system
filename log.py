from db import DBManager
from datetime import datetime

class Logging:
    def __init__(self):
        self.db_manager = DBManager()

    def write_log(self, id_user, action, details):
        timestamp = datetime.now().strftime("%H:%M:%S %d.%m.%Y")
        if id_user != 0:
            result = self.db_manager.user_get_information(id_user)
            surname, name, patronymic, position = result
            if surname == "Администратор":
                username = surname
            else:
                username = f"{surname} {name} {patronymic} ({position})"
        else:
            username = "Система"
        log_entry = f"{timestamp} | {username} | {action} | {details}\n"

        try:
            with open('system_logs.log', 'a', encoding='utf-8') as log_file:
                log_file.write(log_entry)
        except Exception as e:
            print(f"Ошибка записи в лог: {e}")