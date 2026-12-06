from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from .models import Job, Application
from django.core.mail import send_mail
from django.views.decorators.http import require_POST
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
# APPLY TO JOB
# --------------------------
@login_required
def apply_job(request, pk):

    job = get_object_or_404(Job, pk=pk)

    if request.user.user_type == "recruiter":
        messages.error(
            request,
            "Recruiters cannot apply to jobs."
        )
        return redirect(
            "jobs:job_detail",
            job_id=job.pk
        )

    if request.method == "POST":

        # Prevent duplicate applications
        if Application.objects.filter(
            job=job,
            freelancer=request.user
        ).exists():

            messages.warning(
                request,
                "You have already applied for this job."
            )

            return redirect(
                "jobs:job_detail",
                job_id=job.pk
            )

        resume = request.FILES.get("resume")

        if resume:

            Application.objects.create(
                job=job,
                freelancer=request.user,
                resume=resume
            )

            messages.success(
                request,
                "Application submitted successfully!"
            )

            return redirect(
                "jobs:freelancer_dashboard"
            )

        else:

            messages.error(
                request,
                "Resume is required."
            )

    return render(
        request,
        "jobs/apply_job.html",
        {"job": job}
    )
   # --------------------------
# DELETE JOB
# --------------------------
@login_required
def delete_job(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    job.delete()

    messages.success(
        request,
        "Job deleted successfully."
    )

    return redirect(
        "jobs:recruiter_dashboard"
    )



# --------------------------
# RECRUITER DASHBOARD
# --------------------------
@login_required
def recruiter_dashboard(request):
    if request.user.user_type != "recruiter":
        messages.error(request, "Only recruiters can access this dashboard.")
        return redirect("jobs:job_list")

    status_filter = request.GET.get("status", "all")

    jobs = Job.objects.filter(recruiter=request.user).order_by("-created_at")
    all_applications = Application.objects.filter(job__recruiter=request.user)

    applications = all_applications
    if status_filter != "all":
        applications = all_applications.filter(status=status_filter)

    context = {
        "jobs": jobs,  # this was missing
        "posted_jobs": jobs.count(),
        "total_applications": all_applications.count(),
        "shortlisted": all_applications.filter(status="under_review").count(),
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
@require_POST
def update_application_status(request, app_id, status):
    application = get_object_or_404(
        Application, id=app_id, job__recruiter=request.user
    )
    job = application.job

    if status not in ("accepted", "rejected"):
        messages.error(request, "Invalid status.")
        return redirect("jobs:job_applicants", job_id=job.id)

    if application.status == status:
        messages.info(request, f"Application is already {status}.")
        return redirect("jobs:job_applicants", job_id=job.id)

    application.status = status
    application.save()

    person = application.freelancer
    name = person.get_full_name() or person.username

    if status == "accepted":
        subject = f"Application accepted: {job.title}"
        body = (f"Hi {name},\n\nGood news! Your application for {job.title} "
                "has been accepted. We will contact you about the next steps."
                "\n\nRegards,\nSkillConnect")
    else:
        subject = f"Application update: {job.title}"
        body = (f"Hi {name},\n\nThank you for applying for {job.title}. "
                "We will not be moving forward with your application."
                "\n\nWe wish you the best.\nSkillConnect")

    try:
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [person.email])
        messages.success(request, f"Application {status} and email sent.")
    except Exception as e:
        messages.warning(request, f"Status saved, but email failed: {e}")

    return redirect("jobs:job_applicants", job_id=job.id)