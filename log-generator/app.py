import logging
import random
import time

logging.basicConfig(
    filename='/logs/application.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

messages = [
    "User Login Successful",
    "Database Connected",
    "Payment Processed",
    "Server Started",
    "API Request Received"
]

errors = [
    "Database Connection Failed",
    "API Timeout",
    "Internal Server Error",
    "Authentication Failed"
]

while True:
    if random.randint(1, 5) == 5:
        logging.error(random.choice(errors))
    else:
        logging.info(random.choice(messages))

    time.sleep(2)