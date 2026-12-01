class Task:
    # This is the setup method (i.e. constructor) for the Task class
    # This runs automatically when a new instance of the Task class is created
    def __init__(self, id: int, title: str, completed: bool=False) -> None: # Type hints are added for method parameters and its return type # Fields with defaults should come after the fields without default
        # Initialize the instance variables with the provided values (instance attributes)
        self.id = id
        self.title = title
        self.completed = completed

    def mark_completed(self):
        self.completed = True
        print(f"Task '{self.title}' is completed")


# if __name__ == "__main__":
#     my_task = Task(id=1, title="Update user manual", completed=False)
#     my_task.mark_completed()
#     print(my_task) # <__main__.Task object at 0x000001E2D3DD8590> # Default representation of the object
#     print(my_task.completed)  # Output: True

"""
Case A: Running the file directly
(__name__ == "__main__") --> Indicates that the file is being run directly
Whenever Python runs a file, it automatically creates a special built-in variable called __name__.
If the file is being run directly, __name__ is set to "__main__".
It reads and stored the Task class blueprint in memory.
Python checks if __name__ == "__main__": -> True, it executes the code block under it. If False, it skips the code block.
my_task will be created with completed set to False as per the default value. 
Then my_task.mark_completed() method will be called and my_task.completed will be set to True. 
If the file is being imported as a module, __name__ is set to the module's name.

Case B: Importing the file as a module (which is followed in this project)
basic_class.py is imported as a module in basic_class_usage.py
Python sets __name__ to "basic_class" (i.e. the module's name). 
It reads and stores the Task class blueprint in memory, but it does not execute the code block under if __name__ == "__main__": because the condition evaluates to False.
So my_task will not be created automatically and mark_completed() will not be called. 
"""

    
