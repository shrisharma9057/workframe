import mysql.connector
from fastapi.responses import HTMLResponse
from fastapi import FastAPI , Form
from fastapi import FastAPI
app = FastAPI()
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Monika@9664",
        database="student_db"
    )
@app.get("/") 
def home():
    return {"massage":"hello world"}

@app.get("/about")
def about():
    return {"name":"ram sharma","age":25}

from pydantic import BaseModel

class Student(BaseModel):
    name:str
    age:int
    email:str
@app.post("/student")    
def add_student(student: Student):
    return{
        "name": student.name,
        "age": student.age,
        "email": student.email
    }
@app.get("/form", response_class=HTMLResponse)
def form():
    return """
<!DOCTYPE html>
<html>
<head>
<title>Student Registration</title>
<style>
body {
font-family: Arial;
background: #eaf0f8;
display: flex;
justify-content: center;
align-items: center;
min-height: 100vh;
margin: 0;
}

        .container {
            background: white;
            width: 350px;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 5px 20px #aaa;
        }

        h2 {
            text-align: center;
            color: #2457a7;
        }

        label {
            display: block;
            margin-top: 15px;
            font-weight: bold;
        }

        input {
            width: 100%;
            padding: 10px;
            margin-top: 5px;
            box-sizing: border-box;
            border: 1px solid #ccc;
            border-radius: 6px;
        }

        button {
            width: 100%;
            padding: 12px;
            margin-top: 22px;
            background: #2457a7;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-size: 16px;
        }

        button:hover {
            background: #163c78;
        }
    </style>
</head>

<body>
    <div class="container">
        <h2>Student Registration</h2>

        <form action="/submit" method="post">
            <label>Full Name</label>
            <input type="text" name="name" required>

            <label>Age</label>
            <input type="number" name="age" required>

            <label>Email</label>
            <input type="email" name="email" required>

            <button type="submit">Register Now</button>
        </form>
    </div>
</body>
</html>
"""

@app.post("/submit", response_class=HTMLResponse)
def submit(name: str = Form(...), age: int = Form(...), email: str = Form(...)):

    con = get_connection()
    cur = con.cursor()

    query = "INSERT INTO students (name, age, email) VALUES (%s, %s, %s)"
    values = (name, age, email)

    cur.execute(query, values)
    con.commit()

    cur.close()
    con.close()

    return f"""
    <h2>Registration Successful!</h2>
    <p>Name: {name}</p>
    <p>Age: {age}</p>
    <p>Email: {email}</p>
    <a href="/form">Add Another Student</a>
    """