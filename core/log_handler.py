import datetime
import os

# Normal log for relevant entries
log_path = "" 
log_created = False
log_created_time = None

# Extra detailed log especially for debugging purposes
detailed_log_path =  "" 
detailed_log_created = False
detailed_log_created_time = None


# Ensure normal log existence
try:
    log_path = "logs/log.txt"
    with open(log_path, encoding="utf-8") as f:
        log = [line.strip() for line in f if line.strip()]

except FileNotFoundError:
    log_path = "logs/log.txt"
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    log_created = True
    log_created_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')


# Ensure detailed log existence
try:
    detailed_log_path = "logs/detailed_log.txt"
    with open(log_path, encoding="utf-8") as f:
        log = [line.strip() for line in f if line.strip()]

except FileNotFoundError:
    detailed_log_path = "logs/detailed_log.txt"
    os.makedirs(os.path.dirname(detailed_log_path), exist_ok=True)
    detailed_log_created = True
    detailed_log_created_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')


# -- Functions --

# Create normal log entry
def log_message(message):
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(message + "\n")

def lm(message):
    log_message(message)


# Create normal log entry
def detailed_log_message(message):
    with open(detailed_log_path, "a", encoding="utf-8") as f:
        f.write(message + "\n")

def lm_d(message):
    detailed_log_message(message)


# Clear file
def clear_log():
    with open(log_path, "w", encoding="UTF-8") as f:
        f.write("")
    log_message(f"\nLog cleared at {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# Log creation entry
if log_created == True:
    log_message(f"File not found. New log created at {log_created_time}\n")

if detailed_log_created == True:
    detailed_log_message(f"File not found. New detailed log created at {log_created_time}\n")
