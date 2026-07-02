import logging
import os

def setup_logger():
    log_dir = "e:/QA/qa-assignment-tichi/automation/logs"
    os.makedirs(log_dir, exist_ok=True)
    
    logger = logging.getLogger("TichiAutomation")
    logger.setLevel(logging.INFO)
    
    # Avoid duplicate handlers
    if not logger.handlers:
        file_handler = logging.FileHandler(os.path.join(log_dir, "execution.log"), encoding='utf-8')
        console_handler = logging.StreamHandler()
        
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(name)s - %(message)s')
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
    return logger
