from dotenv import load_dotenv
from pprint import pprint
import requests
import os

load_dotenv()

key = os.getenv("API_KEY")
print(f"Loaded API Key: {key}")
