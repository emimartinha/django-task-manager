from django.contrib import admin
from .models import Project, Task

# Register the Project and Task models with the Django admin site.
# This allows administrators to manage projects and tasks in the
# built-in admin interface.
admin.site.register(Project)
admin.site.register(Task)
