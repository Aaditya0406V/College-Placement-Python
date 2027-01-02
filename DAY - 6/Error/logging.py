import logging
logging.basicConfig(filename="newfile.txt",level=logging.DEBUG)
logging.debug("this indicate the debugging information")
logging.info("this indicate the important information")
logging.error("this indicate the error information")
logging.warning("this indicate the warning information")
logging.critical("this indicate the critical information")