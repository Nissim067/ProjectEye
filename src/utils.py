import ulid
import os
from dotenv import load_dotenv

load_dotenv()

def generate_session_id():
    team = os.getenv("TEAM_NAME", "ProjectEye").replace(" ", "-")
    return f"{team}-{ulid.new().str}"

def get_user_context(user_id, all_data):
    """
    Extract relevant context for a specific user.
    """
    users = all_data.get("users", [])
    locations = all_data.get("locations", [])
    mails = all_data.get("mails", [])
    sms = all_data.get("sms", [])
    
    # Find user
    user = next((u for u in users if u["BioTag"] == user_id), None)
    
    # Find recent locations
    user_locations = [l for l in locations if l["BioTag"] == user_id]
    
    # Find relevant communications
    user_mails = [m for m in mails if m["BioTag"] == user_id]
    user_sms = [s for s in sms if s["BioTag"] == user_id]
    
    return {
        "user_profile": user,
        "recent_locations": user_locations[-5:], # Last 5 locations
        "recent_mails": user_mails[-3:], # Last 3 mails
        "recent_sms": user_sms[-3:] # Last 3 sms
    }
