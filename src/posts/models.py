from django.db import models
from django.conf import settings
from django.utils import timezone
from django.core.exceptions import ValidationError
from helpers import linkedin

User = settings.AUTH_USER_MODEL

# Create your models here.
class post(models.Model):
    user = models.ForeignKey(User , on_delete= models.CASCADE) #if user is deleted it deletes all the posts from my database
    content = models.TextField()
    share_on_linkedin = models.BooleanField(default=False)
    shared_at_linkedin = models.DateTimeField(auto_now=False, auto_now_add=False, null=True, blank=True)

    def clean(self,*args,**kwargs):
        super().clean(*args,**kwargs)
        if self.share_on_linkedin:
            self.varify_can_share_onlinkedin()

    def save(self,*args,**kwargs):
        if self.shared_at_linkedin:
            self = self.perform_share_on_linkedin(save=False)
        super().save(*args,**kwargs)
        

    def perform_share_on_linkedin(self,save = False):
        self.share_on_linkedin = False
        try:
            linkedin.post_to_linkedin(self.user,self.content)
        except:
            raise ValidationError({
                "content":"Could not share on linkedin"
            })
        self.shared_at_linkedin = timezone.now()
        if save:
            self.save()
        return self


    def varify_can_share_onlinkedin(self):  #check validations errors
        if len(self.content)<5:
            raise ValidationError({
                "content":"content must be more then 5 letters"
            })
        if self.shared_at_linkedin:
            raise ValidationError({
                "content":"Content is already shared on linkedin",
                "shared_on_linkedin":"Content is already shared on linekdin"
            })
        try:
            linkedin.get_linkedin_userdetails(self.user)
        except:
            raise ValidationError({
                "user":"This user is not connected to linkedin"
            })