from django.db import models

# Constants for choices
BOARD_NAME = [
    ('UP_Board', 'UP Board'),
    ('CBSE_Board', 'CBSE Board'),
    ('ICSC_Board', 'ICSC Board'),
    ('Other', 'Other')
]

CLASS_NAME = [
    ('High School', 'High School'),
    ('Intermediate', 'Intermediate'),
    ('Graduation', 'Graduation'),
    ('Diploma', 'Diploma')
]

LANGUAGE_PROFICIENCY = [
    ('Basic', 'Basic'),
    ('Intermediate', 'Intermediate'),
    ('Fluent', 'Fluent'),
    ('Native', 'Native')
]

# Contact Information
class ContactInformation(models.Model):
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    linkedin_profile = models.URLField(blank=True, null=True)
    GitHub = models.URLField(blank=True, null=True)
    # portfolio_website = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return self.email

# Professional Summary
class ProfessionalSummary(models.Model):
    summary = models.TextField()

    def __str__(self):
        return self.summary[:50] + '...'

# Work Experience Model
class WorkExperience(models.Model):
    is_experienced = models.BooleanField(default=False,null=True)  # Indicates if the person has experience
    job_title = models.CharField(max_length=100, blank=True, null=True)
    company_name = models.CharField(max_length=100, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)  # Can be null if currently employed
    responsibilities = models.TextField(blank=True, null=True)
    
    def __str__(self):
        if self.is_experienced:
            return f"{self.job_title} at {self.company_name}"
        return "Fresher"

# Updated Education
class Education(models.Model):
    board_name = models.CharField(choices=BOARD_NAME, max_length=20)
    class_name = models.CharField(choices=CLASS_NAME, max_length=20)
    college_name = models.CharField(max_length=200)
    course_name = models.CharField(max_length=50)
    start_date = models.IntegerField()
    end_date = models.IntegerField()
    grade = models.CharField(max_length=20, blank=True, null=True)
    total_marks = models.CharField(max_length=20, blank=True, null=True)
    obtain_marks = models.CharField(max_length=20, blank=True, null=True)
    

    def __str__(self):
        return f"{self.course_name} from {self.college_name}"

# Skills
class Skill(models.Model):
    skills = models.CharField(max_length=200)
    
    def __str__(self):
        return self.skills

# Certifications
class Certification(models.Model):
    certification_name = models.CharField(max_length=100)
    issuing_organization = models.CharField(max_length=100)
    issue_date = models.DateField(null=True)
    expiration_date = models.DateField(blank=True, null=True)
    certification_umage=models.ImageField(upload_to='certification_image',null=True, blank=True)

    def __str__(self):
        return self.certification_name

# Projects
class Project(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=500, null=True, blank=True)
    key_features = models.JSONField(default=list, blank=True)  # Stores key features as a list
    technologies_used =models.JSONField(default=list, blank=True)
    project_url = models.URLField(blank=True, null=True)
    thumbnail = models.ImageField(upload_to='project_images/thumbnail/',null=True)  # Note: corrected the path


    def __str__(self):
        return self.name
    def __str__(self):
        return f"Image for {self.thumbnail}"
    def get_technologies_used_list(self):
        # Return key features as a list (stored as a list in JSONField)
        return self.technologies_used
    def get_key_features_list(self):
        # Return key features as a list (stored as a list in JSONField)
        return self.key_features

class ProjectImage(models.Model):
    project = models.ForeignKey(Project, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='project_images/')  # Note: corrected the path

    def __str__(self):
        return f"Image for {self.project.name}"

# Languages
class Language(models.Model):
    language_name = models.CharField(max_length=50)
    proficiency = models.CharField(choices=LANGUAGE_PROFICIENCY, max_length=20)

    def __str__(self):
        return f"{self.language_name} ({self.proficiency})"

# Hobbies & Interests
class Hobby(models.Model):
    hobby_name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.hobby_name

# References
class Reference(models.Model):
    name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    contact_information = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} from {self.company}"


class Payment(models.Model):
    order_id = models.CharField(max_length=100, unique=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    upi_id = models.CharField(max_length=100)  # UPI ID for receiving payments
    qr_code = models.ImageField(upload_to='qrcodes/', blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('completed', 'Completed'), ('failed', 'Failed')],
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.order_id} - {self.status}"
