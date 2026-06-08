import os 
import logging


class LogGen:
    @staticmethod
    def logs():
        path=(os.path.abspath(os.getcwd())+"\\logs\\automation.logs")
        logger=logging.getLogger(__name__)
        logger.setLevel(logging.DEBUG)
        formatter=logging.Formatter('%(asctime)s:%(levelname)s:%(message)s',datefmt='%m/%d/%Y  %I:%M:%S %p')
        file_handller=logging.FileHandler(path)
        file_handller.setFormatter(formatter)
        logger.addHandler(file_handller)
        return logger 
                


        
