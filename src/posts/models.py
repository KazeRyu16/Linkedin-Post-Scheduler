from django.db import models
from django.conf import settings
from django.utils import timezone
from django.core.exceptions import ValidationError
from helpers import linkedin
from datetime import timedelta

import inngest
from scheduler.client import inngest_client

User = settings.AUTH_USER_MODEL

class post(models.Model):
    user = models.ForeignKey(User , on_delete= models.CASCADE) #if user is deleted it deletes all the posts from my database
    content = models.TextField()
    share_now = models.BooleanField(default=None,null=True,blank=True)
    share_at = models.DateTimeField(auto_now=False,auto_now_add=False,null=True,blank=True)
    share_completed_at = models.DateTimeField(auto_now=False, auto_now_add=False, null=True, blank=True)
    shared_on_linkedin = models.BooleanField(default=False)
    shared_at_linkedin = models.DateTimeField(auto_now=False, auto_now_add=False, null=True, blank=True)

    def clean(self,*args,**kwargs):
        super().clean(*args,**kwargs)
        if self.share_now is None and self.share_at is None:
            raise ValidationError(
                {"share_now":"Please select when you wanna share"},
                {"share_at":"Please select when you wanna share"})
        if self.shared_on_linkedin:
            self.varify_can_share_onlinkedin()

    def Schedule_platform(self):
        platform = []
        if self.shared_on_linkedin:
            platform.append("linkedin")
        return platform

    def save(self,*args,**kwargs):
        do_schedule_post = False
        if all([
            self.share_now is not None or self.share_at is not None,
            self.share_completed_at is None
        ]):
            do_schedule_post = True
        if self.share_now:
            self.share_at = timezone.now()

        super().save(*args,**kwargs)
        if do_schedule_post :
            # time_delay = (timezone.now() + timedelta(seconds=10)).timestamp() * 1000
            # if self.share_now:
            #     time_delay = (timezone.now() + timedelta(seconds=20)).timestamp() * 1000
            # elif self.share_at:
            #     time_delay = (self.share_at + + timedelta(seconds=20)).timestamp() * 1000

            inngest_client.send_sync(
                inngest.Event(
                    name = "posts/post.scheduler",
                    event_id = "posts/post.scheduler.{self.id}",
                    data = {"object_id":self.id},
                    # ts = int(time_delay)
                )
            )
    
    def perform_share_on_linkedin(self):
        if self.shared_at_linkedin:
            return self
        try:
            linkedin.post_to_linkedin(self.user,self.content)
        except:
            raise ValidationError({
                "content":"Could not share on linkedin"
            })
        self.shared_at_linkedin = timezone.now()
        type(self).objects.filter(pk=self.pk).update(
        shared_at_linkedin=self.shared_at_linkedin)
        return self

    def varify_can_share_onlinkedin(self):  #check validations errors
        if len(self.content)<5:
            raise ValidationError({
               "content must be more then 5 letters"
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