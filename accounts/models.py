from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # Profile fields
    profile_picture = models.ImageField(upload_to='profiles/', null=True, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    phone_number = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=100, blank=True)
    profile_image = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    
    # Professional fields
    headline = models.CharField(max_length=200, blank=True)  
    skills = models.TextField(blank=True) 
    experience_years = models.IntegerField(null=True, blank=True)
    
    # Account type
    USER_TYPE_CHOICES = [
        ('freelancer', 'Freelancer'),
        ('recruiter', 'Recruiter'),
    ]
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='freelancer')
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.username} - {self.get_user_type_display()}"