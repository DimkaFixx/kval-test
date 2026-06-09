from datetime import date

from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
class Event(models.Model):
    title = models.CharField(max_length=200, blank=False)
    location = models.CharField(max_length=150)
    event_date = models.DateField()
    max_guests = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

    def clean(self):
        if not self.title or self.title.strip() == "":
            raise ValidationError("Title cannot be null")
        if self.event_date > date.today():
            raise ValidationError("event date cannot be in the future")
        if not self.max_guests > 0:
            raise ValidationError("max number of guests must be more then zero")
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
        
        