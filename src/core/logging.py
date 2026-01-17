import os
import logging
import logging.config
import atexit
import yaml


def setup_logging():
    """
    Load the config from the 'configs/logging_config.yaml' location.

    If the configuration enables a QueueHandler this is enabled to
    start and stop on exit
    """
    logging_config = os.path.join(
        os.path.dirname(__file__), "configs/logging_config.yaml"
    )

    if os.path.exists(logging_config):
        with open(logging_config) as f:
            config = yaml.safe_load(f)
        logging.config.dictConfig(config)
        message = "Config from dict config"
        try:
            queue_handler = logging.getHandlerByName("queue_handler")
            if queue_handler is not None and hasattr(queue_handler, "listener"):
                queue_handler.listener.start()
                atexit.register(queue_handler.listener.stop)
                message += " | Queue listener started..."
        except Exception as e:
            message += f" | Direct logging started... Queue failed: {e}"
    else:
        logging.basicConfig(level=logging.INFO)
        message = "Basic config"

    LOGGER = logging.getLogger(__name__)
    LOGGER.info(f"Logging started | Using: {message}")
