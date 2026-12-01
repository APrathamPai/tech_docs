class Task:
    # Class attributes: defined directly inside the class, outside __init__
    # These are shared across ALL instances of the Task class
    platform: str = "To-Do App" # type hints used for variable type
    total_tasks: int = 0 # type hints used for variable type

    def __init__(self, id: int, title: str, completed: bool = False) -> None: # Type hints are added for method parameters and its return type
        # Instance attributes: unique to each specific Task object
        self.id = id
        self.title = title
        self.completed = completed

        # Increment the shared class attribute every time a new task is created
        Task.total_tasks += 1

    def mark_completed(self) -> None:
        self.completed = True
        print(f"Task '{self.title}' is completed")


if __name__ == "__main__":
    # Create two separate Task instances
    task1 = Task(id=1, title="Update user manual")
    task2 = Task(id=2, title="Review pull request")

    # Instance attributes hold different values for each object
    print(f"Task 1 title: {task1.title}")  # Update user manual
    print(f"Task 2 title: {task2.title}")  # Review pull request

    # Class attributes are shared across all instances
    print(f"Task 1 platform: {task1.platform}")  # To-Do App
    print(f"Task 2 platform: {task2.platform}")  # To-Do App
    print(f"Total tasks created: {Task.total_tasks}")  # 2 because we have created two instances of Task

"""
We can use following references:
task1.title/ task2.title
Task.platform/ Task.total_tasks

task1.platform, task2.platform --> Works for reading
task1.platform = "New Platform" --> Works for writing, but affects only task1 instance
Task.platform = "New Platform" --> Works for writing, affects all instances

Similarly,
task1.total_tasks, task2.total_tasks --> Works for reading
task1.total_tasks = 10 --> Works for writing, but affects only task1 instance
Task.total_tasks = 10 --> Works for writing, affects all instances
"""
