from django.db import models
from django.contrib.auth.models import User  # Add this import


# Create your models here.
class Task(models.Model):
    STATUS_CHOICES = [
        ('TODO', 'To Do'),
        ('INPROGRESS', 'In Progress'),
        ('DONE', 'Done'),
    ]
    
    # title = models.CharField(max_length=200)
    # description = models.TextField(blank=True)
    # status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')
    # due_date = models.DateField(null=True, blank=True)
    # created_at = models.DateTimeField(auto_now_add=True)


    # Add this line - links task to user
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title