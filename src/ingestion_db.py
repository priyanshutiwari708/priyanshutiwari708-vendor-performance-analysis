import pandas as pd
import os
import pandas as pd  # <-- Ye missing tha tumhare code me
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine('sqlite:///inventory.db')

def ingest_db(df, table_name, conn):
    '''This function ingests a pandas DataFrame into the SQLite database'''
    try:
        # Saving dataframe to database
        df.to_sql(table_name, con=conn, if_exists='replace', index=False)
        logging.info(f"Successfully ingested data into {table_name} table.")
    except Exception as e:
        logging.error(f"Error ingesting data into {table_name}: {e}")

def load_raw_data():
    '''This function will load CSV in chunks and ingest into DB'''
    start = time.time()
    
    for file in os.listdir('data'):
        if '.csv' in file:
            table_name = file[:-4]
            logging.info(f'Ingesting {file} into db in chunks...')
            
            # Read the CSV in chunks of 100,000 rows
            chunksize = 100000 
            
            for i, chunk in enumerate(pd.read_csv('data/' + file, chunksize=chunksize)):
                # Replace the table for the first chunk, append for all subsequent chunks
                if_exists_action = 'replace' if i == 0 else 'append'
                
                chunk.to_sql(table_name, con=engine, if_exists=if_exists_action, index=False)
                logging.debug(f'Inserted chunk {i + 1} for {table_name}')
                
    end = time.time()
    total_time = (end - start) / 60
    logging.info('---------- INGESTION COMPLETE ---------')
    logging.info(f'\n Total Time Taken: {total_time} minutes')

if __name__ == '__main__':
    load_raw_data()