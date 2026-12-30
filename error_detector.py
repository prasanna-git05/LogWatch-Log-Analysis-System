def detect_error(log_message):

    if "CRITICAL" in log_message:
        return "CRITICAL"

    elif "ERROR" in log_message:
        return "ERROR"

    elif "WARNING" in log_message:
        return "WARNING"

    elif "INFO" in log_message:
        return "INFO"

    else:
        return "UNKNOWN"