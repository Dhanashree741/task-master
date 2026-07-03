#jsonresponse -> converts python into jeson
from django.http import JsonResponse
from .models import Task
import json
from django.views.decorators.csrf import csrf_exempt

def get_tasks(request):
    tasks = Task.objects.all()
    data = []
    for task in tasks:
        data.append({
         "id"       :task.id,
         "title"    : task.title,
         "category" :task.category,
         "completed"    :task.completed,
         "priority" :task.priority
        })
    return JsonResponse(data, safe=False)

@csrf_exempt
def create_tasks(request):
    if request.method == "POST":
        body = json.loads(request.body)
        task = Task.objects.create(
            title=body["title"],
            category=body["category"],
            priority=body["priority"]
        )
        
        return JsonResponse({
            "message": "Task created",
            "id": task.id
        })
        
    return JsonResponse({
        "error" : "POST request required"
    })
    
@csrf_exempt
def delete_tasks(request,task_id):
    if request.method == "DELETE":
        try:
            task = Task.objects.get(id=task_id)
            task.delete()
            return JsonResponse({
                "message" : "Task deleted"
            })
        except Task.DoesNotExist:
            return JsonResponse({
                "error":"Task not found"
            }, status=404)
            
    return JsonResponse({
        "error":"DELETE request required"
    })
    
@csrf_exempt
def update_task(request, task_id):
    if request.method == "PUT":
        try:
            task = Task.objects.get(id=task_id)
            body = json.loads(request.body)
            task.title = body["title"]
            task.category = body["category"]
            task.priority = body["priority"]
            task.save()
            return JsonResponse({
                "message": "Task updated"
            })
        except Task.DoesNotExist:
            return JsonResponse({
                "error": "Task not found"
            }, status=404)
    return JsonResponse({
        "error": "PUT request required"
    })    
            