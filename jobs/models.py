from django.db import models
from django.conf import settings
User = settings.AUTH_USER_MODEL
class Job(models.Model):
    LEVEL_CHOICES = [
        ('internship', 'Internship'),
        ('entry','Entry'),
        ('mid','Mid'),
        ('senior','Senior'),
    ]
    recruiter = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    skills = models.CharField(max_length=400, help_text="comma seperated skills")
    pay_range = models.DecimalField(max_digits=8,decimal_places=2, null=True, blank=True)
    experience_level= models.CharField(max_length=20, choices= LEVEL_CHOICES , default= 'entry')
    is_active =models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.title} ({self.recruiter})"


class Application(models.Model):
    STATUS_CHOICES = [
        ('applied','Applied'),
        ('under_review','Under Review'),
        ('accepted','Accepted'),
        ('rejected','Rejected'),
    ]

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)  # <-- IMPORTANT FIX

    freelancer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('job','freelancer')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.freelancer} -> {self.job.title}"
