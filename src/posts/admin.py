from django.contrib import admin
# Register your models here.
from .models import post

class postadmin(admin.ModelAdmin):
     list_filter = ['shared_at_linkedin']
    #list_display = ["content","shared_at_linkedin"]

     def get_list_display(self, request, *args, **kwargs): # to view the elements in rows and columns in admin pannel
        if request.user.is_superuser:
              return['user','content','shared_at_linkedin']
        return ['content','shared_at_linkedin']

    #superuser gets to view every users post whereas staffs get to see only thier posts
     def get_queryset(self, request):
         user = request.user # takes the user from the https 
         qs = super().get_queryset(request) #storing the class function
         if user.is_superuser: #checking if the user is super user
              return qs  #is its superuser,return the full queryset
         return qs.filter(user=request.user) #if its not superuser,return only the querys on the user tht came from request.user

     def has_delete_permission(self, request, obj=None):
        if request.user.is_superuser:
               return True
        if obj is None:
              return False
        return obj.user == request.user and not obj.shared_at_linkedin

     def get_readonly_fields(self, request, obj ,*args,**kwargs):
         print(obj)
         if obj and obj.shared_at_linkedin:
              return['user','content','shared_at_linkedin','shared_on_linkedin']
         if request.user.is_superuser:
              return['shared_at_linkedin']
         return['user','shared_at_linkedin','shared_on_linkedin']
         
     def save_model(self, request, obj, form, change):
          if not change:
               obj.user = request.user
          super().save_model(request, obj, form, change)

admin.site.register(post, postadmin) 