from datetime import datetime, timezone
import time
import uuid


def main():
    # Generate a random UUID string on startup and store it in memory
    random_string = str(uuid.uuid4())

    try:
        while True:
            # Get current UTC timestamp formatted to milliseconds (ISO 8601)
            timestamp = datetime.now(timezone.utc).strftime(
                "%Y-%m-%dT%H:%M:%S.%f"
            )[:-3] + "Z"

            # Print the timestamp and stored string
            print(f"{timestamp}: {random_string}", flush=True)

            # Wait 5 seconds before the next output
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nApplication stopped.")


if __name__ == "__main__":
    main()
