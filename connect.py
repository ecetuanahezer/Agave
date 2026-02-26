from google.cloud import bigquery as bq
import pandas as pd
#client connection
c = bq.Client.from_service_account_json("agave-case-data-analytics-access-key.json")
def run_query(query: str) -> pd.DataFrame:
    return c.query(query).to_dataframe()