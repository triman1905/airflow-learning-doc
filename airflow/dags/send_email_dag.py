from airflow import DAG
from airflow.operators.email import EmailOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'airflow',
    'start_date': datetime.now() - timedelta(days=1),
}

with DAG(
    dag_id='send_email_dag',
    default_args=default_args,
    description='Send an email using EmailOperator',
    schedule=None,
    catchup=False
) as dag:

    send_email = EmailOperator(
        task_id='send_email_task',
        to='recipient@example.com',
        subject='Test Email from Airflow',
        html_content='<p>This is a test email sent from Airflow DAG.</p>',
    )
