from dotenv import load_dotenv
import os

load_dotenv()
key = os.getenv("WEATHER_API_KEY")

if key:
    print("Find the Key", key[:4] + "****")
else:
    print("Not Find the Key")