from error_detector import detect_error


def read_logs(file_path):

    with open(file_path, "r") as file:
        logs = file.readlines()

    error_count = 0
    warning_count = 0
    critical_count = 0

    for log in logs:

        log_type = detect_error(log)

        print(f"Log Type: {log_type} | Message: {log.strip()}")

        if log_type == "ERROR":
            error_count += 1

        elif log_type == "WARNING":
            warning_count += 1

        elif log_type == "CRITICAL":
            critical_count += 1

    print("\n----- LOG SUMMARY -----")
    print("Total Errors:", error_count)
    print("Total Warnings:", warning_count)
    print("Total Critical Errors:", critical_count)