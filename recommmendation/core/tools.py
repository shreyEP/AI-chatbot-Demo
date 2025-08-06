from langchain_core.tools import tool
from .models import Service, ServiceInteraction, User # Make sure to import User
from django.db.models import F, Sum
from pgvector.django import L2Distance
import numpy as np
import re

@tool
def create_service_tool(name_and_description: str) -> str:
    """
    Creates a new service in the database.
    Input should be a string in the format: 'Service Name|Service Description'
    """
    try:
        parts = name_and_description.split('|', 1)
        if len(parts) != 2:
            return "  Input must be in the format: name|description"

        name, description = parts[0].strip(), parts[1].strip()
        if not name or not description:
            return "  Both name and description are required."

        service = Service(name=name, description=description)
        service.save()
        return f"  Created service: {name}"

    except Exception as e:
        return f"  Error creating service: {e}"


@tool
def record_service_interaction_tool(interaction_details: str) -> str:
    """
    Records a user's interaction (view, like, use) with a service.
    The input MUST be a string in the exact format: 'user_id|service_id|action'
    For example, a valid input would be: '123|456|like'
    The 'action' must be one of 'view', 'like', or 'use'.
    """
    try:
        # The print statement is great for debugging!
        print(f"Tool received input: '{interaction_details}'")


        # 1. Parse the input string
        parts = interaction_details[1:len(interaction_details)-1].split('|')
        print(parts)
        if len(parts) != 3:
            return "Error: Input must be in the format: user_id|service_id|action"

        user_id_str, service_id_str, action = [part.strip() for part in parts]

        user_id = int(user_id_str)
        service_id = int(service_id_str)
 
        valid_actions = ['view', 'like', 'use'] # Or ServiceInteraction.ACTION_WEIGHTS.keys()
        if action not in valid_actions:
            return f"Error: Invalid action '{action}'. Must be one of {list(valid_actions)}."
 
        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return f"Error: User with ID {user_id} not found."

        try:
            service = Service.objects.get(pk=service_id)
        except Service.DoesNotExist:
            return f"Error: Service with ID {service_id} not found."
 
        interaction = ServiceInteraction(user=user, service=service, action=action)
        interaction.save()
 
        return f"Successfully recorded interaction: User '{user.username}' performed action '{action}' on service '{service.name}'."

    except ValueError: 
        return f"Error: Could not convert user_id or service_id to a number. Received: '{user_id_str}', '{service_id_str}'. Please ensure they are valid integers."
    except Exception as e: 
        return f"An unexpected error occurred: {e}"

@tool
def recommend_services_tool(query: str) -> str:
    """
    Recommends services based on a user's text description of what they are looking for.
    Input should be a string describing the desired service, e.g., 'a good place for a haircut'.
    """
    try:
        # 1. Tokenize the user's query to get keywords
        # A more extensive list of common words to ignore for better keyword matching.
        stop_words = {
            'a', 'an', 'the', 'is', 'in', 'it', 'of', 'for', 'on', 'with', 'to', 'and', 'or', 
        }
        query_keywords = set(re.findall(r'\b\w+\b', query.lower())) - stop_words

        if not query_keywords:
            return "  Please provide a more descriptive query to get recommendations."

        # 2. Find and score services based on keyword matching
        all_services = Service.objects.all()
        if not all_services.exists():
            return "  There are no services available to recommend at this time."

        recommendations = []
        for service in all_services:
            service_text = (service.name + ' ' + (service.description or '')).lower()
            service_words = set(re.findall(r'\b\w+\b', service_text))
            
            # Calculate a match score based on common keywords
            match_score = len(query_keywords.intersection(service_words))
            
            if match_score > 0:
                recommendations.append({'service': service, 'score': match_score})

        # 3. Sort recommendations by score and get the top result
        recommendations.sort(key=lambda x: x['score'], reverse=True)
        top_recs = recommendations[:3] # Get only the single best match

        if not top_recs:
            return f"  No services found matching your more specific description: '{query}'."

        # 4. Format the output string
        recommended_names = [rec['service'].name for rec in top_recs]
        return f"  Based on your request, you might like: {', '.join(recommended_names)}"

    except Exception as e:
        return f"  An unexpected error occurred during recommendation: {e}"
