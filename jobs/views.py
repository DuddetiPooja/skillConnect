from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from .models import Job, Application
from .forms import JobForm, ApplicationForm

User = settings.AUTH_USER_MODEL


# --------------------------
# JOB LIST (HOME PAGE)
# --------------------------
@login_required
def job_list(request):
    jobs = Job.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})


# --------------------------
# JOB DETAIL
# --------------------------
@login_required
def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id, is_active=True)
    user_application = None

    if request.user.user_type == 'freelancer':
        user_application = Application.objects.filter(
            job=job, freelancer=request.user
        ).first()
        return render(request, 'jobs/job_detail.html', {
            'job': job,
            'user_application': user_application
        })

    elif request.user.user_type == 'recruiter' and job.recruiter == request.user:
        applications = job.applications.all()
        return render(request, 'jobs/job_detail.html', {
            'job': job,
            'applications': applications
        })

    else:
        messages.error(request, "You do not have permission to view this job.")
        return redirect('jobs:job_list')


# --------------------------
# CREATE JOB
# --------------------------
@login_required
def create_job(request):
    if request.user.user_type != 'recruiter':
        messages.error(request, "Only recruiters can create jobs.")
        return redirect('jobs:job_list')

    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user
            job.save()
            messages.success(request, "Job created successfully.")
            return redirect('jobs:job_detail', job_id=job.id)
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = JobForm()

    return render(request, 'jobs/create_job.html', {'form': form})


# --------------------------
# APPLY TO JOB
# --------------------------
@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if request.user.user_type == "recruiter":
        messages.error(request, "Recruiters cannot apply to jobs.")
        return redirect("jobs:job_detail", job_id=job.pk)

    if request.method == "POST":
        resume = request.FILES.get("resume")

        if resume:
            Application.objects.create(
                job=job,
                freelancer=request.user,
                resume=resume
            )
            messages.success(request, "Application submitted successfully!")
            return redirect("jobs:freelancer_dashboard")
        else:
            messages.error(request, "Resume is required.")

    return render(request, "jobs/apply_job.html", {"job": job})


# --------------------------
# RECRUITER DASHBOARD
# --------------------------
@login_required
def recruiter_dashboard(request):
    if request.user.user_type != "recruiter":
        messages.error(request, "Only recruiters can access this dashboard.")
        return redirect("jobs:job_list")

    status_filter = request.GET.get("status", "all")

    jobs = Job.objects.filter(recruiter=request.user)
    applications = Application.objects.filter(job__recruiter=request.user)

    if status_filter != "all":
        applications = applications.filter(status=status_filter)

    context = {
        "posted_jobs": jobs.count(),
        "total_applications": Application.objects.filter(
            job__recruiter=request.user
        ).count(),
        "shortlisted": applications.filter(status="under_review").count(),
        "applications": applications,
        "status_filter": status_filter,
    }

    return render(request, "jobs/recruiter_dashboard.html", context)


# --------------------------
# FREELANCER DASHBOARD
# --------------------------
@login_required
def freelancer_dashboard(request):
    if request.user.user_type != "freelancer":
        messages.error(request, "Only freelancers can access this dashboard.")
        return redirect('jobs:job_list')

    jobs = Job.objects.all().order_by('-created_at')
    applications = Application.objects.filter(
        freelancer=request.user
    ).order_by('-created_at')

    return render(request, "jobs/freelancer_dashboard.html", {
        "jobs": jobs,
        "applications": applications,
    })


# --------------------------
# VIEW JOB APPLICANTS
# --------------------------
@login_required
def job_applicants(request, job_id):
    job = Job.objects.get(id=job_id)
    applicants = Application.objects.filter(job=job)

    return render(request, 'jobs/job_applicants.html', {
        'job': job,
        'applicants': applicants
    })
#--------------------------
# Update Application Status
#--------------------------
@login_required
def update_application_status(request, app_id, status):
    if request.user.user_type !="recruiter":
        messages.error(request, "Only recruiters can update aplication status.")
        return redirect("jobs:job_list")
    application = get_object_or_404(Application, id=app_id)
    if application.job.recruiter != request.user:
        messages.error(request, "You are not authorized to update this application.")
        return redirect("jobs:job_list")
    if status not in dict(Application.STATUS_CHOICES):
        messages.error(request, "Invalid status.")
        return redirect("jobs:job_list")

    application.status = status
    application.save()

    messages.success(request, "Application status updated successfully.")
    return redirect("jobs:recruiter_dashboard")
