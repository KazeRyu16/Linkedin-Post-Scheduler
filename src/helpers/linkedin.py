from django.contrib.auth import get_user_model
import requests


def get_linkedin_userdetails(user):
        linkedin_user_auth = user.socialaccount_set.filter(provider="linkedin").first()
        if linkedin_user_auth is None:
            raise Exception("Linkedin is incorrect")
        return linkedin_user_auth

def get_share_headers(linkedin_social):
        tokens = linkedin_social.socialtoken_set.all()
        if not tokens.exists():
             raise Exception("Tokens are invalid")
        social_token = tokens.first()
        return {
            "Authorization" : f"Bearer {social_token.token}",
            "X-Restli-Protocol-Version": "2.0.0"
            }

def post_to_linkedin(user, text):
    User = get_user_model()
    if not isinstance(user,User):
        raise Exception("Must be a user")
    linkedin_social = get_linkedin_userdetails(user)
    linkedin_user_id = linkedin_social.uid
    if not linkedin_user_id:
         raise Exception("Invalid user id")
    headers = get_share_headers(linkedin_social)
    endpoint = "https://api.linkedin.com/v2/ugcPosts"
    payload = {
        "author": f"urn:li:person:{linkedin_user_id}",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": f"{text}"
                },
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }

    response =  requests.post(endpoint,json = payload,headers=headers)
    try:
         response.raise_for_status()
    except:
         raise Exception("Invalid post")
    return response
            