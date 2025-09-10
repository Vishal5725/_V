from django.shortcuts import render

# Import DRF (Django REST Framework) modules for API views, permissions, and viewsets
from rest_framework import generics, permissions, viewsets
from django.contrib.auth.models import User
from .serializers import UserSerializer, TaskSerializer
from .models import Task


# User creation view

# This view is used for user signup (creating new users)
class UserCreateView(generics.CreateAPIView):
    # Queryset is required for DRF generic views, though we only create users here
    queryset = User.objects.all()
    # Use the custom serializer to handle password hashing
    serializer_class = UserSerializer
    # Allow anyone to access this endpoint (no authentication required for signup)
    permission_classes = [permissions.AllowAny]


# Task managemnent views

# ViewSet handles multiple operations (list, create, update, delete) for Task model
class TaskViewSet(viewsets.ModelViewSet):
    # Use TaskSerializer for converting Task objects to/from JSON
    serializer_class = TaskSerializer
    # Only authenticated users can access task operations
    permission_classes = [permissions.IsAuthenticated]
    
    # Override queryset to return only tasks created by the currently logged-in user
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

    # Override create method so that the 'user' field is automatically set
    def perform_create(self, serializer):
        # Save the task and assign the logged-in user as the owner
        serializer.save(user=self.request.user)
