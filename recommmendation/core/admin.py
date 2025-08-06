from django.contrib import admin
from .models import Service, ServiceInteraction

admin.site.register(Service)
admin.site.register(ServiceInteraction)
