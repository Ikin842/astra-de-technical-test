import typer
from loguru import logger
import pandas as pd
from services import postgres_svc

app = typer.Typer()

@app.command()
def run():
    AutoIngest().run()

class AutoIngest:

    def __init__(self):
        self.db = postgres_svc
        self.datasets = [
            {
                "path": "resources/customers_raw.csv",
                "table": "customers"
            },
            {
                "path": "resources/sales_raw.csv",
                "table": "sales"
            },
            {
                "path": "resources/after_sales_raw.csv",
                "table": "after_sales"
            },
            {
                "path": "resources/customer_address_raw.csv",
                "table": "customers_address"
            }
        ]

    def run(self):
        logger.info("🚀 Starting Auto Ingest...")
        self.db.connect()
        for dataset in self.datasets:
            self.process_dataset(dataset)

        logger.success("✅ All data successfully ingested to PostgreSQL")

    def process_dataset(self, dataset: dict):
        try:
            logger.info(f"📥 Reading file: {dataset['path']}")
            df = pd.read_csv(dataset["path"])
            logger.info(f"📊 {dataset['table']} shape: {df.shape}")
            logger.debug(f"\n{df.head()}")

            self.db.ingest(
                df,
                table_name=dataset["table"],
                schema="bronze"
            )

            logger.success(f"✅ Ingested → {dataset['table']}")

        except Exception as e:
            logger.error(f"❌ Failed processing {dataset['path']}: {e}")
            raise