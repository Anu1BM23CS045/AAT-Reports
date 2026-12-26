import boto3
import watchtower
import logging
import time

# Connect to AWS CloudWatch
boto3_session = boto3.Session(region_name="ap-south-1")
logs_client = boto3_session.client("logs")

# Set up logger
logger = logging.getLogger("ApacheMonitor")
logger.setLevel(logging.DEBUG)

# Send logs to CloudWatch
cloudwatch_handler = watchtower.CloudWatchLogHandler(
    log_group="/myapp/logs",
    stream_name="apache-realtime-stream",
    boto3_client=logs_client,
    send_interval=5
)
logger.addHandler(cloudwatch_handler)

# Also print to terminal
console_handler = logging.StreamHandler()
logger.addHandler(console_handler)

# Apache log file path
LOG_FILE = r"C:\xampp\apache\logs\access.log"

def parse_log_line(line):
    if '404' in line:
        return 'ERROR', f"ERROR: Page not found — {line.strip()}"
    elif '500' in line:
        return 'ERROR', f"ERROR: Server error — {line.strip()}"
    elif '401' in line:
        return 'ERROR', f"ERROR: Unauthorized access — {line.strip()}"
    elif '403' in line:
        return 'ERROR', f"ERROR: Forbidden access — {line.strip()}"
    elif '301' in line or '302' in line:
        return 'WARN', f"WARN: Redirect detected — {line.strip()}"
    else:
        return 'INFO', f"INFO: Request served — {line.strip()}"

def tail_log_file(file_path):
    with open(file_path, 'r') as f:
        f.seek(0, 2)
        print("Monitoring Apache logs...")
        print("Visit http://localhost in your browser to generate logs!")
        print("Press Ctrl+C to stop\n")

        while True:
            line = f.readline()
            if line:
                level, message = parse_log_line(line)
                if level == 'ERROR':
                    logger.error(message)
                elif level == 'WARN':
                    logger.warning(message)
                else:
                    logger.info(message)
            else:
                time.sleep(1)

tail_log_file(LOG_FILE)



