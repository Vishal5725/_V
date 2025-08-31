from django.contrib import admin
from.models import *
# Register your models here.
@admin.register(ContactInformation)
class ContactInformation(admin.ModelAdmin):
    list_display=["phone_number","email","linkedin_profile","GitHub"]

@admin.register(ProfessionalSummary)
class ProfessionalSummary(admin.ModelAdmin):
    list_display=["summary"]

@admin.register(WorkExperience)
class WorkExperience(admin.ModelAdmin):
    list_display=["is_experienced","job_title","company_name","start_date","end_date","responsibilities"]

@admin.register(Education)
class Education(admin.ModelAdmin):
    list_display=["board_name","class_name","college_name","course_name","start_date","end_date","grade","total_marks","obtain_marks"]

@admin.register(Skill)
class Skill(admin.ModelAdmin):
    list_display=["skills"]

@admin.register(Certification)
class Certification(admin.ModelAdmin):
    list_display=["certification_name","issuing_organization","issue_date","expiration_date","certification_umage"]

# Inline model to allow multiple images to be added in the Project admin page
class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1  # Number of extra forms to display for additional images

# Registering the Project model with inlines


# Define the inline model for related images (assuming there’s a related model for images)
class ProjectImageInline(admin.TabularInline):
    model = ProjectImage  # Replace with the actual related model name
    extra = 1  # Number of extra blank forms

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ["name", "description", "display_technologies_used", "project_url","thumbnail"]
    search_fields = ["name", "description"]
    list_filter = ["technologies_used"]
    inlines = [ProjectImageInline]  # Adding the inline images model

    # Displaying key features in a more readable format
    def display_key_features(self, obj):
        return ', '.join(obj.key_features) if obj.key_features else 'N/A'
    display_key_features.short_description = 'Key Features'

    # Displaying technologies used in a more readable format
    def display_technologies_used(self, obj):
        return ', '.join([tech["name"] for tech in obj.technologies_used]) if obj.technologies_used else 'N/A'
    display_technologies_used.short_description = 'Technologies Used'


@admin.register(Language)
class Language(admin.ModelAdmin):
    list_display=["language_name","proficiency"]

@admin.register(Hobby)
class Hobby(admin.ModelAdmin):
    list_display=["hobby_name"]

@admin.register(Reference)
class Reference(admin.ModelAdmin):
    list_display=["name","job_title","company","contact_information"]