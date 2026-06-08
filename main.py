from fastapi import FastAPI

app = FastAPI()
# Mridul = FastAPI()

# @Mridul.get("/")
@app.get("/")
def hello():
    return {"message" : "Hello Duniya"}

# @Mridul.get("/about")
@app.get("/about")
def about():
    return {"message" : "Mridul is a Future of AI"} 