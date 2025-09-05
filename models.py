from django.db import models

class ContactForm(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.username

class Feedback(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    # Add the phone field
    department = models.CharField(max_length=100)
    message = models.TextField()
    online_status = models.CharField(max_length=20)



    def __str__(self):
        return self.username

    
    


class JobApplication(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)
    experience = models.CharField(max_length=10, choices=(
        ('0-2', '0-2 years'),
        ('2-4', '2-4 years'),
        ('4-6', '4-6 years'),
        ('6-8', '6-8 years'),
    ))
    message = models.TextField()

    def __str__(self):
        return self.username

