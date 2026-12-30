
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from error_detector import detect_error
from report_generator import generate_report


class LogHandler(FileSystemEventHandler):

    def on_modified(self, event):

        if not event.is_directory and event.src_path.endswith("app.log"):

            print("\nNew log activity detected!")

            with open(event.src_path, "r") as file:
                logs = file.readlines()

            errors = []

            for log in logs:
                log_type = detect_error(log)

                if log_type in ["ERROR", "CRITICAL"]:
                    errors.append(log.strip())

            print("Latest log entries:")

            for log in logs[-5:]:
                print(log.strip())

            generate_report(errors)


def start_monitoring():

    path = "sample_logs"

    event_handler = LogHandler()
    observer = Observer()

    observer.schedule(event_handler, path, recursive=False)
    observer.start()

    print("💜 LogWatch Live Monitoring Started!")
    print("Waiting for log file changes...")
    print("Press CTRL + C to stop.")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()
        print("Monitoring stopped.")

    observer.join()


if __name__ == "__main__":
    start_monitoring()



