from datetime import datetime

LOG_FILE = "logs/audit.log"


def write_log(message):

    with open(LOG_FILE, "a") as file:

        file.write(
            f"{datetime.now()} : {message}\n"
        )