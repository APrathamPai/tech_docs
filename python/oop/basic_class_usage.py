# This file demonstrates the usage of the Task class defined in basic_class.py (Importing as a module)
from basic_class import Task # Python module names cannot start with a number and hence 01_basic_class.py was not used as the module name.

# Create a new task instance
my_task = Task(id=1, title="Update user manual", completed=False) 
# we can also write my_task = Task(1, "Update user manual", False)

# Mark the task as completed
my_task.mark_completed() # Calling the method of the Task instance to mark it as completed