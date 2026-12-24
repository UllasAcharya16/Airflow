from airflow.sdk import dag,task

@dag(
    dag_id = "versioned_dag",
)
def versioned_dag():
    
    @task.python
    def first_task():
        print("this is the first task")
   
    @task.python
    def second_task():
        print("this is the second task")     
    
    @task.python
    def third_task():
        print("this is the third task")
    
    @task.python
    def fourth_task():
        print("this is the fourth task")    
     
    @task.python
    def versioned_task():
        print("this is the versioned  task , This is version 2")   
        
    # Defining the task dependencies

    first = first_task()
    second = second_task()
    third = third_task()
    fourth = fourth_task()
    versioned = versioned_task()
    first >> second >> third >> versioned
    
#Instantiating the dag
versioned_dag()