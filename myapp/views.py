from django.http import HttpResponse, JsonResponse
from .models import Project, Task
from django.shortcuts import get_object_or_404, render

# View functions for the myapp application.

def hello(request, username=None):
    # Return a personalized greeting when a username is provided.
    if username:
        return HttpResponse(f"Hello, {username}!")
    # Fallback greeting when no username is present.
    return HttpResponse("Hello, World!")

def about(request):
    # Render the about page with a sample username value.
    username = "Emiliano"
    return render(request, 'about.html', {'username': username})

def index(request):
    # Render the homepage with a title value passed to the template.
    title = "Welcome to my Django App"
    return render(request, 'index.html', {'title': title})

def projects(request):
    # Fetch all Project objects from the database.
    projects = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects})

def tasks(request):
    # Fetch all Task objects from the database.
    tasks = Task.objects.all()
    return render(request, 'task.html', {'tasks': tasks})

def create_task(request):
    # Handle POST requests to create a new task.
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        project_id = request.POST.get('project_id')
        # Retrieve the project or return 404 if it does not exist.
        project = get_object_or_404(Project, id=project_id)
        task = Task.objects.create(title=title, description=description, project=project,done=False)
        return JsonResponse({'message': 'Task created successfully', 'task_id': task.id})
    # Render the task creation form for GET requests.
    return render(request, 'create_task.html')

def create_project(request):
    # Handle POST requests to create a new project.
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        project = Project.objects.create(name=name, description=description)
        return JsonResponse({'message': 'Project created successfully', 'project_id': project.id})
    # Render the project creation form for GET requests.
    return render(request, 'create_project.html')