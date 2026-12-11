import inngest
from django.utils import timezone
from .client import inngest_client
from posts import models
from posts.models import post
from datetime import timedelta

def workflow_share_on_linkedin_node(instance):
    try:
        print("Checking LinkedIn permissions...")
        instance.varify_can_share_onlinkedin()

        print("Calling LinkedIn API...")
        instance = instance.perform_share_on_linkedin()

        print("LinkedIn publishing completed!")

        return True, "Shared on LinkedIn"

    except Exception as e:
        print("LINKEDIN ERROR:", repr(e))
        raise


@inngest_client.create_function(
    fn_id="post_scheduler",
    trigger=inngest.TriggerEvent(event="posts/post.scheduler"),
) 

def post_scheduler(ctx: inngest.Context) -> str:
    print(ctx.event)
    from posts.models import post
    object_id = ctx.event.data.get("object_id")
    try:
        instance = post.objects.get(id=object_id)
    except post.DoesNotExist:
        return "instance missing"
    share_platform = instance.Schedule_platform()
                
    if "linkedin" in share_platform:
        # ctx.step.sleep("linkedin-sleeper",30*1000)
        if instance.share_now:
            publish_date = timezone.now()
        else:
            publish_date = instance.share_at + timedelta(seconds=3)

        ctx.step.sleep_until("linkedin-sleeper-schedule", publish_date)

        ctx.step.run("linkedin-share-workflow",lambda:workflow_share_on_linkedin_node(instance))


    qs = post.objects.filter(id=object_id) 
    qs.update(share_completed_at=timezone.now())
    # instance.share_completed_at = timezone.now()
    # instance.save()
    return "done"

