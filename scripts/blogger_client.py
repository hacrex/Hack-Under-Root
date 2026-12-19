import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

def connect():
    creds = Credentials(token=None, refresh_token=os.environ["BLOGGER_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token", client_id=os.environ["BLOGGER_CLIENT_ID"], client_secret=os.environ["BLOGGER_CLIENT_SECRET"], scopes=["https://www.googleapis.com/auth/blogger"])
    return build("blogger", "v3", credentials=creds, cache_discovery=False), os.environ["BLOGGER_BLOG_ID"]
