from django import forms
from .models import Job, Application

class JobForm(forms.ModelForm):
    class Meta:
        model=Job
        fields = ['title','description','skills','pay_range','experience_level','is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows':4}),
            'skills': forms.TextInput(attrs={'placeholder':'e.g. Python, Django, REST'}),

        }
class ApplicationForm(forms.ModelForm):
    class Meta:
        model=Application
        fields = ['resume']
        widget=forms.ClearableFileInput(attrs={'accept':'.pdf,.doc,.docx'})
        