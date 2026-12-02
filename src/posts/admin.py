from django.contrib import admin

# Register your models here.
from .models import post

class postadmin(admin.ModelAdmin):
    list_display = ["user","content","shared_at_linkedin"]


admin.site.register(post, postadmin)