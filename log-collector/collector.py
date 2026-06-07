import time

log_file = "/logs/application.log"

print("Starting Log Collector...")

while True:
    try:
        with open(log_file, "r") as file:
            lines = file.readlines()

        if lines:
            print(lines[-1].strip())

    except Exception as e:
        print(e)

    time.sleep(3)