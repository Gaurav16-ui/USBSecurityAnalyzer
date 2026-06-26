"""USB Threat Detector - entry point."""
import logging
from core.logger_setup import setup_logging
from database.database import init_db
from ui.dashboard import App


def main():
    setup_logging()
    log = logging.getLogger("main")
    log.info("Starting USB Threat Detector")
    init_db()
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
