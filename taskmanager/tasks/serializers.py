# Import Django REST Framework serializers to convert Django models to JSON and vice versa
from rest_framework import serializers
# Import the default Django User model for authentication
from django.contrib.auth.models import User


# Serializer for the User model
class UserSerializer(serializers.ModelSerializer):
    # Password is write-only (can be set but never returned in API responses)
    password = serializers.CharField(write_only=True)

    class Meta:
        # This serializer is linked to the built-in User model
        model = User
        # Fields we want to expose in the API
        fields = ("id", "username", "password", "email")

    # Overriding the default create method to properly hash passwords
    def create(self, validated_data):
        # Create a new User instance with username and email
        # Fixed type for : "enail" → "email"
        user = User(
            username=validated_data["username"],
            email=validated_data["email"]
        )
        # Use Django’s built-in method to hash the password
        user.set_password(validated_data["password"])
        # Save user in the database
        user.save()
        return user


# Import your custom Task model
from .models import Task

# Serializer for the Task model
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        # Link this serializer to the Task model
        model = Task
        # Include all fields from the Task model
        fields = "__all__"
        # The 'user' field is read-only (automatically set, not editable by clients)
        read_only_fields = ("user",)
