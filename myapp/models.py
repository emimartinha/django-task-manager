from django.db import models

# Define the database models for the application.

class Project(models.Model):
    # Project name with a maximum length of 100 characters.
    name = models.CharField(max_length=100)
    # Longer text field for project description.
    description = models.TextField()
    # Automatically set when the project is first created.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Display the project name when the object is converted to string.
        return self.name

class Task(models.Model):
    # Link each task to a project. If the project is deleted, delete tasks too.
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    # Task title shown in lists and forms.
    title = models.CharField(max_length=100)
    # Detailed description of the task.
    description = models.TextField()
    # Status field to mark whether the task is completed.
    done = models.BooleanField(default=False)
    # Automatically set when the task is created.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title + " (" + self.project.name + ")"