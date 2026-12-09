import inngest 
import inngest.django
from .client import inngest_client


from .functions import (
    post_scheduler
)

scheduler_innggest_view_path = inngest.django.serve(inngest_client,[post_scheduler])