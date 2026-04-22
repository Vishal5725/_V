from django.shortcuts import render,get_object_or_404
from .models import *

# Home page
def home(request):
    professional_summary = ProfessionalSummary.objects.first()  # Assuming a single summary
    context = {
        'professional_summary': professional_summary,
    }
    return render(request, 'home.html', context)

# About page
def about(request):
    contact_info = ContactInformation.objects.first()  # Assuming a single contact info entry
    professional_summary = ProfessionalSummary.objects.first()
    skills = Skill.objects.all()
    languages = Language.objects.all()
    hobbies = Hobby.objects.all()
    context = {
        'contact_info': contact_info,
        'professional_summary': professional_summary,
        'skills': skills,
        'languages': languages,
        'hobbies': hobbies,
    }
    return render(request, 'about.html', context)

# Projects page
def project(request):
    # Fetch all projects from the database
    projects = Project.objects.all()

    # Prepare each project's key features as a list
    for project in projects:
        project.key_features_list = project.get_key_features_list()
        project.technologies_used_list = project.get_technologies_used_list()

    context = {
        'projects': projects,
    }
    return render(request, 'project.html', context)

# Project Images Page
def project_details(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    project_images = ProjectImage.objects.filter(project=project)

    context = {
        'project': project,
        'project_images': project_images
    }
    return render(request, 'project_details.html', context)


# Resume page
def resume(request):
    education = Education.objects.all()
    work_experiences = WorkExperience.objects.all()
    certifications = Certification.objects.all()
    skills = Skill.objects.all()
    context = {
        'education': education,
        'work_experiences': work_experiences,
        'certifications': certifications,
        'skills': skills,
    }
    return render(request, 'resume.html', context)

# Contact page
def contact(request):
    contact_info = ContactInformation.objects.first()  # Assuming a single contact info entry
    references = Reference.objects.all()
    context = {
        'contact_info': contact_info,
        'references': references,
    }
    return render(request, 'contact.html', context)
def Animation(request):

    return render(request, 'Animation.html')


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import (
    ContactInformation, ProfessionalSummary, WorkExperience,
    Education, Skill, Certification, Project, Language, Hobby, Reference,
)
from .serializers import (
    ContactInformationSerializer, ProfessionalSummarySerializer,
    WorkExperienceSerializer, EducationSerializer, SkillSerializer,
    CertificationSerializer, ProjectSerializer, LanguageSerializer,
    HobbySerializer, ReferenceSerializer, PortfolioFullSerializer,
)


class PortfolioFullView(APIView):
    """Single public endpoint — returns all portfolio data."""
    permission_classes = [AllowAny]

    def get(self, request):
        data = {
            'contact': ContactInformationSerializer(
                ContactInformation.objects.first()).data,
            'summary': ProfessionalSummarySerializer(
                ProfessionalSummary.objects.first()).data,
            'work_experiences': WorkExperienceSerializer(
                WorkExperience.objects.all(), many=True).data,
            'education': EducationSerializer(
                Education.objects.all(), many=True).data,
            'skills': SkillSerializer(
                Skill.objects.all(), many=True).data,
            'certifications': CertificationSerializer(
                Certification.objects.all(), many=True).data,
            'projects': ProjectSerializer(
                Project.objects.prefetch_related('images').all(), many=True).data,
            'languages': LanguageSerializer(
                Language.objects.all(), many=True).data,
            'hobbies': HobbySerializer(
                Hobby.objects.all(), many=True).data,
            'references': ReferenceSerializer(
                Reference.objects.all(), many=True).data,
        }
        return Response(data)


class ProjectListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        projects = Project.objects.prefetch_related('images').all()
        return Response(ProjectSerializer(projects, many=True).data)


class ProjectDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        try:
            project = Project.objects.prefetch_related('images').get(pk=pk)
        except Project.DoesNotExist:
            return Response({'detail': 'Not found.'}, status=404)
        return Response(ProjectSerializer(project).data)
