# core/models.py
from django.db import models
from pgvector.django import VectorField
from django.contrib.auth.models import User
from .ai_models import get_embedding_model # <-- UPDATED

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    embedding = VectorField(dimensions=384, null=True, blank=True)

    def save(self, *args, **kwargs):
        # Generate embedding only if it's missing
        if not self.embedding:
            embedding_model = get_embedding_model() # <-- UPDATED
            text = f"{self.name}: {self.description}"
            self.embedding = embedding_model.encode(text).tolist()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class ServiceInteraction(models.Model):
    ACTION_WEIGHTS = {
        'view': 1,
        'like': 2,
        'use': 3
    }
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    action = models.CharField(max_length=20, choices=[(a, a.capitalize()) for a in ACTION_WEIGHTS])
    timestamp = models.DateTimeField(auto_now_add=True)