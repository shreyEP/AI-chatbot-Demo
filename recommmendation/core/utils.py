# core/utils.py
import numpy as np
from .models import ServiceInteraction

def get_user_profile_vector(user):
    """
    Calculates a user's profile vector based on their interactions.
    Returns a numpy array or None if no interactions exist.
    """
    if not user.is_authenticated:
        return None

    interactions = ServiceInteraction.objects.filter(user=user).select_related('service')
    if not interactions.exists():
        return None

    weighted_vectors = []
    total_weight = 0

    for interaction in interactions: 
        weight = ServiceInteraction.ACTION_WEIGHTS.get(interaction.action, 0)
        
        # Get the service's embedding vector
        embedding = np.array(interaction.service.embedding)
        
        weighted_vectors.append(embedding * weight)
        total_weight += weight

    if not weighted_vectors or total_weight == 0:
        return None

    # Calculate the weighted average of the vectors
    user_profile_vector = np.sum(weighted_vectors, axis=0) / total_weight
    return user_profile_vector.tolist()
