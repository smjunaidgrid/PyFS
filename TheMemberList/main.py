from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import sqlite3

app = FastAPI()
templates = Jinja2Templates(directory="templates")

def get_users():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute("SELECT email FROM Users")
    users = cursor.fetchall()

    conn.close()
    return users

@app.get("/")
def home():
    return {"message":"Go to /members"}

@app.get("/members",response_class=HTMLResponse)
def members(request:Request):
    users = get_users()
    return templates.TemplateResponse("members.html",
                                      {
                                        "request" : request,
                                        "users" : users
                                      })
