from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json

# ⭐ IMPORTANT: You MUST import find_cycles here
from .scoring import score_tasks, suggest_top_tasks, find_cycles


@csrf_exempt
def analyze_tasks(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)

    try:
        body = json.loads(request.body.decode("utf-8"))
    except:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    tasks = body if isinstance(body, list) else body.get("tasks", [])
    if not isinstance(tasks, list):
        return JsonResponse({"error": "Tasks must be list"}, status=400)

    # Build graph for cycle detection
    graph = {t["id"]: t.get("dependencies", []) for t in tasks}

    cycles = find_cycles(graph)
    if cycles:
        return JsonResponse(
            {"error": "Circular dependencies detected", "cycles": cycles},
            status=400
        )

    # No cycle → score normally
    scored = score_tasks(tasks)
    return JsonResponse({"tasks": scored}, status=200)


@csrf_exempt
def suggest_tasks(request):
    if request.method == "OPTIONS":
        response = JsonResponse({"message": "OK"})
        response["Access-Control-Allow-Origin"] = "*"
        response["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        response["Access-Control-Allow-Headers"] = "Content-Type"
        return response

    if request.method != "POST":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        body = json.loads(request.body)
        tasks = body.get("tasks", [])
        weights = body.get("weights")
    except:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    result = suggest_top_tasks(tasks, weights)
    return JsonResponse({"suggestions": result}, safe=False)
