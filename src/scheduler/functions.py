import inngest

from .client import inngest_client

@inngest_client.create_function(
    fn_id="my_function",
    trigger=inngest.TriggerEvent(event="app/my_function"),
) 

def my_function(ctx: inngest.Context) -> str:
    print(ctx.event)
    return "done"