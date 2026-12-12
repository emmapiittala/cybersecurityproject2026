from django.db import models
from django.conf import settings
class Cleaning(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    date = models.DateTimeField('cleaning date')
    author = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,
    )