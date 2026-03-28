import subprocess
import json
from loguru import logger


class AirflowService:

    def __init__(self, container_name="airflow-docker-airflow-webserver-1"):
        self.container_name = container_name

    def trigger(self, dag_id: str):
        try:
            cmd = [
                "docker",
                "exec",
                self.container_name,
                "airflow",
                "dags",
                "trigger",
                dag_id
            ]

            result = subprocess.run(cmd, capture_output=True, text=True)

            logger.info(result.stdout)

            if result.returncode != 0:
                raise Exception(result.stderr)

            logger.success(f"DAG {dag_id} triggered")

        except Exception as e:
            logger.error(f"Failed trigger DAG: {e}")
            raise


if __name__ == "__main__":
    airflow_service = AirflowService()
    airflow_service.trigger("hello_world_dag")