from fastapi import FastAPI
 
app = FastAPI()

@app.get("/")

def about():
    return("hellow how are ")