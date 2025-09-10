from rest_framework import serializers
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("id", "username", "password",'email')

    def create(self, validated_data):
        user = User(
            username=validated_data["username"],
            email=validated_data["enail"]
        )
        user.set_password(validated_data["password"])
        user.save()
        return user


from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ("user",)
