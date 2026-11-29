from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

# Create your models here.
class post(models.Model):
    user = models.ForeignKey(User , on_delete= models.CASCADE) #if user is deleted it deletes all the posts from my database
    content = models.TextField()
    share_on_linkedin = models.BooleanField(default=False)
    share_at_linkedin = models.DateTimeField(auto_now=False, auto_now_add=False, null=True, blank=True)