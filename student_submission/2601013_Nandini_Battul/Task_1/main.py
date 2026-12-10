from fastapi import FastAPI

app = FastAPI()

@app.get("/Welcome")
def greet():
    return {
        "message" : "Welcome to My First API"
    }

#Addition    
@app.get("/add")
def add(a:int,b:int):
    sum = a+b
    return f"sum:{sum}"
#Substraction
@app.get("/sub")
def sub(a:int,b:int):
    diff = a-b
    return f"Substract:{diff}"
#Multiplication
@app.get("/mul")
def mul(a:int,b:int):
    mul = a*b
    return f"Multiplication:{mul}"
#Division
@app.get("/div")
def div(a:int,b:int):
    div = a/b
    return f"Division:{div}"