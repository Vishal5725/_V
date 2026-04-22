from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name="index"),
    path('contact', views.contact, name="contact"),
    path('projects', views.project, name="project"),
    path('project/<int:project_id>/', views.project_details, name="project_details"),
    path("resume", views.resume, name="resume"),
    path("about", views.about, name="about"),
    path("Animation", views.Animation, name="Animation"),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

# # Serving media files in development
# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
