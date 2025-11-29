from logging_setup import setup_logger
from etl import extract, transform, load

INPUT = 'sample.csv'
OUTPUT = 'cleaned_output.csv'
LOG = 'etl_logs.log'

logger = setup_logger(name='etl', log_file=LOG)

logger.info("=== ETL started ===")
rows = extract(path=INPUT, logger=logger)
cleaned = transform(rows=rows, logger=logger)
load(rows=cleaned, out_path=OUTPUT, logger=logger)
logger.info("=== ETL finished ===")