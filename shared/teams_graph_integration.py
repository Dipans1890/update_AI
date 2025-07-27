import requests
import os
from dotenv import load_dotenv

# Load environment variables (make sure .env has your Azure creds)
load_dotenv()

GRAPH_API_BASE = "https://graph.microsoft.com/v1.0"

TENANT_ID = os.getenv("AZURE_TENANT_ID")
CLIENT_ID = os.getenv("AZURE_CLIENT_ID")
CLIENT_SECRET = os.getenv("AZURE_CLIENT_SECRET")

def get_access_token():
    """
    Authenticate with Microsoft Graph API using Client Credentials Flow
    """
    token_url = f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token"
    data = {
        "grant_type": "client_credentials",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": "https://graph.microsoft.com/.default"
    }
    response = requests.post(token_url, data=data)
    response.raise_for_status()
    return response.json()["access_token"]

def list_upcoming_meetings(user_id):
    """
    List upcoming meetings for a specific user
    """
    token = get_access_token()
    url = f"{GRAPH_API_BASE}/users/{user_id}/events"
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.get(url, headers=headers)
    
    if res.status_code == 200:
        events = res.json().get("value", [])
        for e in events:
            print(f"Meeting: {e['subject']} at {e['start']['dateTime']}")
        return events
    else:
        print("❌ Error fetching meetings:", res.text)
        return []

def join_meeting_link(event_id):
    """
    Get the Teams meeting join URL for a given event
    """
    token = get_access_token()
    url = f"{GRAPH_API_BASE}/me/events/{event_id}"
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.get(url, headers=headers)
    
    if res.status_code == 200:
        join_url = res.json().get("onlineMeeting", {}).get("joinUrl")
        print("Join URL:", join_url)
        return join_url
    else:
        print("❌ Error retrieving join link:", res.text)
        return None

if __name__ == "__main__":
    # Test: Replace with a real user email that has meetings scheduled
    test_user = "user@example.com"
    meetings = list_upcoming_meetings(test_user)
    if meetings:
        first_event_id = meetings[0]['id']
        join_meeting_link(first_event_id)
