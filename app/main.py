from  fastapi import FastAPI
from app.routes import user
from app.config import APP_NAME,DEBUG

app=FastAPI(
    title=APP_NAME,
    debug=DEBUG
)


app.include_router(user.router);


@app.get('/')
def root():
    return {"message":f"Welcome to {APP_NAME}"}

