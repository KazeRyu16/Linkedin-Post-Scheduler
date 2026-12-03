from django.contrib import admin

# Register your models here.
from .models import post

class postadmin(admin.ModelAdmin):
    list_filter = ['shared_at_linkedin']
    #list_display = ["content","shared_at_linkedin"]

    def get_list_display(self, request, *args, **kwargs):
        if request.user.is_superuser:
              return['user','content','shared_at_linkedin']
        return ['content','shared_at_linkedin']

    def get_readonly_fields(self, request, obj ,*args,**kwargs):
         print(obj)
         if obj.shared_at_linkedin:
              return['content','shared_at_linkedin']
         return []

admin.site.register(post, postadmin) 