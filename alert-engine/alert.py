import time

log_file = "../logs/application.log"

print("Alert Engine Started")

while True:

    try:
        with open(log_file, "r") as file:
            lines = file.readlines()

        for line in lines[-5:]:

            if "ERROR" in line:
                print("ALERT GENERATED:")
                print(line)

    except Exception as e:
        print(e)

    time.sleep(5)
    