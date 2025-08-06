from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

from pgvector.django import CosineDistance

import json

from .models import Service, ServiceInteraction
from .ai_models import get_embedding_model
from .utils import get_user_profile_vector
from .agent import AI_AGENT_EXECUTOR  

# =======================
# 📌 Service Recommendation View
# =======================

@login_required
def recommend_services(request):
    embedding_model = get_embedding_model()
    query = request.GET.get('q', '').strip()
    user_vector = None 

    if query:
        query_vector = embedding_model.encode(query).tolist()
        services = Service.objects.annotate(
            similarity=CosineDistance('embedding', query_vector)
        ).order_by('similarity')[:10]
    else:
        user_vector = get_user_profile_vector(request.user)
        if user_vector:
            user_profile_exists = True
            services = Service.objects.annotate(
                similarity=CosineDistance('embedding', user_vector)
            ).order_by('similarity')[:10]
        else:
            services = Service.objects.all().order_by('?')[:10]
 

    return render(request, 'recommendations.html', {
        'services': services,
        'query': query
    })

# =======================
# 📌 Service Interaction View
# =======================

@login_required
def interact_with_service(request, service_id, action): 
    service = get_object_or_404(Service, id=service_id)
    
    if action not in ServiceInteraction.ACTION_WEIGHTS:
        return redirect('recommend')

    ServiceInteraction.objects.create(
        user=request.user,
        service=service,
        action=action
    )
    return redirect('recommend')

# =======================
# 📌 Chat UI Page
# =======================

def chat_view(request):
    """
    Renders the chatbot interface.
    """
    return render(request, 'chatbot.html')

# =======================
# 📌 Chat API Endpoint
# =======================

@csrf_exempt
@require_POST
def chat_api(request):
    try:
        data = json.loads(request.body)
        user_input = data.get('message')

        if not user_input:
            return JsonResponse({'error': 'No message provided'}, status=400) 

        result = AI_AGENT_EXECUTOR.invoke({
            "input": user_input
        }) 

        ai_response = result.get("output") if isinstance(result, dict) else str(result)
        return JsonResponse({'reply': ai_response})

    except Exception as e:
        print(f"Chat API Error: {e}")
        return JsonResponse({'error': 'Internal server error'}, status=500)
