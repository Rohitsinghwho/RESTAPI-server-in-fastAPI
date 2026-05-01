from dotenv import load_dotenv
import os

load_dotenv();
#                   key         value
APP_NAME=os.getenv("APP_NAME","FASTAPI App");
DEBUG=os.getenv("DEBUG","False")=="True";
PORT = int(os.getenv("PORT",8000));