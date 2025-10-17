import os
from dotenv import load_dotenv

# This line looks for a .env file and loads all the variables from it
# into the environment for this program to use.
load_dotenv()

# This line reads the specific key named "GOOGLE_API_KEY" from the
# loaded environment and stores it in a Python variable called API_KEY.
API_KEY = os.getenv("GOOGLE_API_KEY")