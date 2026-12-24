from airflow.sdk import dag, task
from airflow.providers.standard.operators.bash import BashOperator


@dag(
    dag_id="operators_dag",
)
def operators_dag():

    @task.python
    def first_task():
        print("this is the first task")

    @task.python
    def second_task():
        print("this is the second task")

    @task.bash
    def bash_task_modern():
        return "echo https://airflow.apache.org/"

    bash_task_old = BashOperator(
        task_id="bash_task_old",
        bash_command="echo https://airflow.apache.org/",
    )

    # Defining the task dependencies
    first = first_task()
    second = second_task()
    modern = bash_task_modern()  # <-- Added () here

    first >> second >> modern >> bash_task_old


# Instantiating the dag
operators_dag()
