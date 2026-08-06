from datetime import datetime


class Logger:

    @staticmethod
    def info(message):

        now = datetime.now().strftime("%H:%M:%S")

        print(f"[{now}] [INFO] {message}")

    @staticmethod
    def warning(message):

        now = datetime.now().strftime("%H:%M:%S")

        print(f"[{now}] [WARNING] {message}")

    @staticmethod
    def error(message):

        now = datetime.now().strftime("%H:%M:%S")

        print(f"[{now}] [ERROR] {message}")
