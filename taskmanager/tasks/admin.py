from django.contrib import admin

from .models import Task
# Register your models here.

# show model on admin panal
admin.site.register(Task)