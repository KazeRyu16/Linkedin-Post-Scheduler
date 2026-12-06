import logging
import inngest
import inngest.django

inngest_client = inngest.Inngest(
    app_id="social_share",
    logger=logging.getLogger("gunicorn"),
)