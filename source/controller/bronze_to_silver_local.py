import json
import typer
import pandas as pd
from loguru import logger
from services import postgres_svc

app = typer.Typer()

@app.command()
def run():
     BronzeToSilver().main()

class BronzeToSilver:

    def __init__(self):
        self.postgres_svc = postgres_svc

    def main(self):
        self.postgres_svc.connect()

        customers_df = self.postgres_svc.read_query("SELECT * FROM bronze.customers")
        sales_df = self.postgres_svc.read_query("SELECT * FROM bronze.sales")

        tables = {
            "customers": self.clean_customers,
            "sales": self.clean_sales,
            "after_sales": lambda df: self.clean_after_sales(df, customers_df, sales_df),
            "customers_address": lambda df: self.clean_customer_addresses(df, customers_df)
        }
        for table_name, clean_func in tables.items():
            query = f"SELECT * FROM bronze.{table_name}"
            df = self.postgres_svc.read_query(query)
            df = clean_func(df)
            logger.info(f"Data {table_name} after cleaning:")
            print(df)
            logger.info("=" * 40)

            self.postgres_svc.ingest(df, table_name=table_name, schema="silver", mode="upsert")
            logger.info(f"Success ingest Table : {table_name}")

    @staticmethod
    def clean_customers(df: pd.DataFrame) -> pd.DataFrame:
        df['dob'] = pd.to_datetime(df['dob'], errors='coerce', dayfirst=True)
        print(df[df['dob'].isna()])
        df['name'] = df['name'].fillna('UNKNOWN').str.strip().str.title()
        df = df.drop_duplicates(subset=['id']).reset_index(drop=True)

        return df

    @staticmethod
    def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
        df['invoice_date'] = pd.to_datetime(df['invoice_date'], format='%Y-%m-%d', errors='coerce')
        df['created_at'] = pd.to_datetime(df['created_at'], format='%Y-%m-%d %H:%M:%S.%f', errors='coerce')

        df['price'] = df['price'].astype(str).str.replace('.', '', regex=False)
        df['price'] = pd.to_numeric(df['price'], errors='coerce')

        df = df.drop_duplicates(subset=['vin'])
        df = df.reset_index(drop=True)

        return df

    @staticmethod
    def clean_after_sales(df: pd.DataFrame, customers_df: pd.DataFrame, sales_df: pd.DataFrame):

        df['service_date'] = pd.to_datetime(df['service_date'], format='%Y-%m-%d', errors='coerce')
        df['created_at'] = pd.to_datetime(df['created_at'], format='%Y-%m-%d %H:%M:%S.%f', errors='coerce')


        df['model'] = df['model'].astype(str).str.strip().str.title()
        df['service_type'] = df['service_type'].astype(str).str.strip().str.upper()
        df['service_ticket'] = df['service_ticket'].astype(str).str.strip()

        df = df.drop_duplicates(subset=['service_ticket'])
        df = df.dropna(subset=['vin', 'customer_id'])
        valid_customers = set(customers_df['id'])
        valid_vins = set(sales_df['vin'])

        df = df[df['customer_id'].isin(valid_customers)]
        df = df[df['vin'].isin(valid_vins)]
        df = df.reset_index(drop=True)

        return df

    @staticmethod
    def clean_customer_addresses(df: pd.DataFrame, customers_df: pd.DataFrame):
        df['created_at'] = pd.to_datetime(df['created_at'], errors='coerce', dayfirst=True)
        df['address'] = df['address'].astype(str).str.strip().str.title()
        df['city'] = df['city'].astype(str).str.strip().str.title()
        df['province'] = df['province'].astype(str).str.strip().str.title()
        df['province'] = df['province'].replace({
            'Dki Jakarta': 'DKI Jakarta'
        })

        df = df.drop_duplicates(subset=['id'])
        valid_customers = set(customers_df['id'])
        df = df[df['customer_id'].isin(valid_customers)]
        df = df.reset_index(drop=True)
        return df