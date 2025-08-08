from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import random
import csv

def print_welcome():
    print('Welcome to Airflow!')

def print_date():
    print(f'Today is {datetime.today().date()}')

def print_random_quote():
    quotes = [
        "Be yourself; everyone else is already taken.",
        "Life is what happens when you're busy making other plans.",
        "In the middle of difficulty lies opportunity.",
        "Success is not final, failure is not fatal."
    ]
    
    selected_quote = random.choice(quotes)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    print(f'Quote of the day: "{selected_quote}"')
    
    # Save quote to CSV log file
    with open('/opt/airflow/quotes_log.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, selected_quote])

with DAG(
    dag_id='welcome_dag',
    start_date=datetime(2025, 8, 6),
    schedule='0 23 * * *',
    catchup=False
) as dag:

    print_welcome_task = PythonOperator(
        task_id='print_welcome',
        python_callable=print_welcome
    )

    print_date_task = PythonOperator(
        task_id='print_date',
        python_callable=print_date
    )

    print_random_quote_task = PythonOperator(
        task_id='print_random_quote',
        python_callable=print_random_quote
    )

    # Set task dependencies
    print_welcome_task >> print_date_task >> print_random_quote_task
