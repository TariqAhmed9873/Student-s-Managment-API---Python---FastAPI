from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

student_record = []

class Student(BaseModel):
    id: int
    name: str
    email: str

@app.get("/Home")
async def std_Roc():
    return {
        "message":"This is for student's Data"
    }

# add students
@app.post("/Add_Students")
async def add_std(student: Student):
   student_record.append(student)
   return{
       "message":"This is about added student Data",
       "Data": student
   }

@app.get("/Show_StudentData")
async def show_data():
    return{
        "Data": student_record
    }

@app.get("/Students_ID")
async def std_id(stdn_id: int):
    for stdn in student_record:
        if stdn.id == stdn_id:
            return stdn
    
    return{
            "Message":"Data Not Found"
        }
    
@app.delete("/Delete_std")
async def delet_std(stdne_id: int):
    for index, stdn in enumerate(student_record):
        if stdn.id == stdne_id:
            student_record.pop(index)
            return{
                "Message":"Student Record is Delete"
            }
    
    return{
        "Message":"Record Not Found"
    }