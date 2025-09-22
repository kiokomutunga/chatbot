from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .utils import get_chatbot_response

@csrf_exempt
def chat(request):
    if request.method == "POST":
        data = json.loads(request.body)
        session_id = data.get("session_id", "default")
        user_message = data.get("message", "")

        reply = get_chatbot_response(session_id, user_message)
        return JsonResponse({"reply": reply})
    return JsonResponse({"error": "Invalid request"}, status=400)

