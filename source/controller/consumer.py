import pandas as pd
import typer
from loguru import logger
from config.base import settings
from config import kafka_config
from services import postgres_svc
from services.airflow_svc import AirflowService

app = typer.Typer()

@app.command()
def run():
    Consumer().main()

class Consumer:
    def __init__(self) -> None:
        self.postgres_svc = postgres_svc
        self.airflow_svc = AirflowService()
        self.dag_name = "bronze_to_silver_dag"

    def main(self):
        consumer = kafka_config.consumer_config()
        logger.info(f"Start Consuming...[{settings.KAFKA_CONSUMER_TOPIC}]")

        try:
            while True:
                messages = consumer.poll(5.0)
                self.postgres_svc.connect()

                for _, message_list in messages.items():
                    for message in message_list:
                        data = message.value.get("data")
                        df = pd.DataFrame(data)

                        count = self.postgres_svc.ingest(
                            df=df, table_name="customers_address", schema="bronze"
                        )

                        if count:
                            logger.info(f"Success Ingest Bronze Table Customer Address Count : {count}")
                            self.airflow_svc.trigger(self.dag_name)


        except KeyboardInterrupt:
            print("Interrupt Keyboard")
        except Exception as err:
            raise err

if __name__ == "__main__":
    app()