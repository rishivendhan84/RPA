import webbrowser
import time
import logging
import sys

CLICKUP_INBOX_URL = "https://app.clickup.com/inbox"

# Configure logging
logging.basicConfig(
    filename="clickup_automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def open_clickup_inbox():
    try:
        logging.info("Starting ClickUp Inbox automation")

        # Open inbox in default browser
        webbrowser.open(CLICKUP_INBOX_URL, new=2)

        # Optional wait for page load
        time.sleep(5)

        logging.info("ClickUp Inbox opened successfully")

    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    open_clickup_inbox()
