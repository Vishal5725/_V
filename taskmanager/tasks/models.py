from django.db import models

# Create your models here.

# Import the User model from Django's built-in authentication system
from django.contrib.auth.models import User

# models for save tasks
class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - created at  {self.created_at}"
