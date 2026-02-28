from django.db import models

# Create your models here.
class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    event_type = models.CharField(max_length=50,default='other')
    date = models.DateField()
    time = models.TimeField()
    venue = models.CharField(max_length=200)
    organizer = models.CharField(max_length=100)
    image = models.ImageField(upload_to='event_images/',blank=True,null=True)
    is_registration_required = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)