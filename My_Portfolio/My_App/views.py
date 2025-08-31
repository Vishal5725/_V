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


import qrcode
from io import BytesIO
from django.core.files.base import ContentFile
from django.shortcuts import render, get_object_or_404
from .models import Payment

def generate_qr(order_id, amount, upi_id):
    upi_link = f"upi://pay?pa={upi_id}&pn=Merchant&mc=&tid={order_id}&tr={order_id}&tn=Payment&am={amount}&cu=INR"
    qr = qrcode.make(upi_link)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    return ContentFile(buffer.getvalue())

def create_payment(request):
    if request.method == 'POST':
        amount = request.POST.get('amount')
        upi = request.POST.get('upiid')
        upi_id = "8840558318@ybl"  # Replace with actual UPI ID
        order_id = f"ORD{Payment.objects.count() + 1}"

        payment = Payment(order_id=order_id, amount=amount, upi_id=upi_id)
        qr_code_image = generate_qr(order_id, amount, upi_id)
        payment.qr_code.save(f"{order_id}.png", qr_code_image)
        payment.save()

        return render(request, 'payment_qr.html', {'payment': payment})
    return render(request, 'create_payment.html')


from django.http import JsonResponse

def confirm_payment(request, order_id):
    payment = get_object_or_404(Payment, order_id=order_id)
    # Simulate payment verification (Replace with actual API call)
    if request.GET.get('status') == 'success':
        payment.status = 'completed'
        payment.save()
        return JsonResponse({'message': 'Payment successful'})
    return JsonResponse({'message': 'Payment pending'})
