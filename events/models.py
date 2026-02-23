from django.db import models
from django.conf import settings

# Create your models here.


class Category (models.Model):

    name = models.CharField(max_length=250)
    description= models.TextField(blank=True)


    def __str__(self):
        return self.name
    

class Event(models.Model):
    name = models.CharField(max_length=250)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=250)    
    Category=models.ForeignKey(Category,on_delete=models.CASCADE)
    rsvps = models.ManyToManyField(
        settings.AUTH_USER_MODEL, 
        related_name='rsvp_events', 
        blank=True
    )
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        null=True,  
        blank=True
    )

    def __str__(self):
        return self.name
    

class Participant(models.Model):
    name=models.CharField(max_length=250)    
 
    email =models.EmailField(max_length=250)
    events =models.ManyToManyField(Event,related_name='participants')

class EventImage(models.Model):
    event = models.OneToOneField(Event, on_delete=models.CASCADE, related_name='image')
    image = models.ImageField(
        upload_to='event_images/', 
        blank=True, 
        default='event_images/default.png'
    )

    def __str__(self):
        return f"{self.event.name} Image" 

