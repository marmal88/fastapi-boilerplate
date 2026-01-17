import os
import logging
import logging.config
import atexit
import yaml

def setup_logging():
    logging_config = os.path.join(os.path.dirname(__file__), "configs/logging_config.yaml")
    if os.path.exists(logging_config):
        with open(logging_config) as f:
            config = yaml.safe_load(f)
        logging.config.dictConfig(config)
        
        logger = logging.getLogger(__name__)
        logger.info("Logging started")

        queue_handler = logging.getHandlerByName("queue_handler")
        if queue_handler is not None and hasattr(queue_handler, "listener"):
            queue_handler.listener.start()
            atexit.register(queue_handler.listener.stop)


