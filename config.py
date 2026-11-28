# Don't Remove Credit Tg - @
# Subscribe YouTube Channel For Amazing Bot @T
# Ask Doubt on telegram @KingVJ01

# One == Physics Wallah (PW)
# Two == ClassPlus (CP)
# Three == Appx

import os

api_id = int(os.environ.get("API_ID", "34494962"))
api_hash = os.environ.get("API_HASH", "01ca8b82b7be1c0e757aea4c5a86bb5f")
bot_token = os.environ.get("BOT_TOKEN", "9035811011:AAFBEHfJ6Ov6KWhZ7NbjFgIQzEtrG2yZc3I")
auth_users = [int(x.strip()) for x in os.environ.get("AUTH_USERS", "8374344492").split(",") if x.strip().isdigit()]

if not api_id: raise ValueError("Set API_ID env var!")
if not api_hash: raise ValueError("Set API_HASH env var!")
if not bot_token: raise ValueError("Set BOT_TOKEN env var!")
if not auth_users: raise ValueError("Set AUTH_USERS env var!")

# Don't Remove Credit Tg - @VJ_Bots
# Subscribe YouTube Channel For Amazing Bot @Tech_VJ
# Ask Doubt on telegram @KingVJ01
