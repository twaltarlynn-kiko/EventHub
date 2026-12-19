from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
 

class User(AbstractUser):
   username = None
   email = models.EmailField(unique=True)
   groups = models.ManyToManyField(
       'auth.Group',
       related_name='eventhub_users',
       blank=True,
   )
   user_permissions = models.ManyToManyField(
       'auth.Permission',
       related_name='eventhub_users',
       blank=True,
   )
   USERNAME_FIELD = 'email'
   REQUIRED_FIELDS = []

class Category(models.Model):
   name = models.CharField(max_length=100)
   slug = models.SlugField(unique=True)
   def __str__(self):
       return self.name

class Event(models.Model):
   title = models.CharField(max_length=200)
   description = models.TextField()
   price = models.DecimalField(max_digits=8, decimal_places=2)
   max_capacity = models.IntegerField()
   category = models.ForeignKey(
       Category,
       on_delete=models.CASCADE
   )
   organizer = models.ForeignKey(
       settings.AUTH_USER_MODEL,
       on_delete=models.CASCADE,
       related_name='organized_events'
   )
   attendees = models.ManyToManyField(
       settings.AUTH_USER_MODEL,
       related_name='registered_events',
       blank=True
   )
   is_active = models.BooleanField(default=True)
   def __str__(self):
       return self.title
   AUTH_USER_MODEL = 'events.User'
 
 