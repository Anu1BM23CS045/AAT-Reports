import logging
import watchtower
import time
import random
import boto3

# Connect to AWS CloudWatch
boto3_session = boto3.Session(region_name="ap-south-1")
logs_client = boto3_session.client("logs")

# Set up logger
logger = logging.getLogger("MyApp")
logger.setLevel(logging.DEBUG)

# Send logs to CloudWatch
cloudwatch_handler = watchtower.CloudWatchLogHandler(
    log_group="/myapp/logs",
    stream_name="python-realtime-stream",
    boto3_client=logs_client,
    send_interval=5
)
logger.addHandler(cloudwatch_handler)

# Also print logs to your terminal
console_handler = logging.StreamHandler()
logger.addHandler(console_handler)

# Simulated real world log events
log_events = [
    ("INFO", "User login successful for user_id=1023"),
    ("INFO", "Payment processed successfully amount=2500"),
    ("ERROR", "Database connection failed after 3 retries"),
    ("WARN", "High memory usage detected at 85 percent"),
    ("ERROR", "Authentication failed for user_id=4521"),
    ("INFO", "API request received GET /home response=200"),
    ("ERROR", "Null pointer exception in payment module"),
    ("WARN", "API response time exceeded 3 seconds"),
    ("INFO", "New user registered email=test@example.com"),
    ("ERROR", "File not found error in upload module"),
]

print("Starting real time log simulator...")
print("Logs are being sent to AWS CloudWatch every 3 seconds")
print("Press Ctrl+C to stop\n")

# Keep sending logs continuously
while True:
    level, message = random.choice(log_events)

    if level == "INFO":
        logger.info(f"INFO: {message}")
    elif level == "ERROR":
        logger.error(f"ERROR: {message}")
    elif level == "WARN":
        logger.warning(f"WARN: {message}")

    time.sleep(3)

