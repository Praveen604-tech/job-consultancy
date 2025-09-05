from django import forms
from .models import ContactForm
from .models import Feedback
from .models import JobApplication



class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactForm
        fields = ['username', 'email', 'message']


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['username', 'email', 'message', 'department', 'online_status']


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['username', 'email', 'phone', 'experience', 'message']