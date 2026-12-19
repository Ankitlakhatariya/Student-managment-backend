from fastapi import FastAPI,HTTPException
import psycopg2
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
load_dotenv()
import os
Base_url='https://student-managment-backend-vp99.onrender.com'
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)



# connection=psycopg2.connect(
#     host='localhost',
#     port='5433',
#     database='postgres',
#     user='postgres',
#     password='Ankit@8865',
  
# )
connection=psycopg2.connect(os.getenv('DATABASE_URL'))


  # Client is a browser and uvicorn is softwear server both run on single local machine so url is   http://127.0.0.1:8000  
# @app.get('/users')
# def get_users(): 
#     return {'message':'Welcome'}  
# # what is the use of raload option

class Student(BaseModel):
    id : int =None
    name : str =None
    course : str =None


# get all student data 
@app.get('/students') # cursor is object to  
#cursur execute execute the sql query 
def get_all_students():
    cursor=connection.cursor() # cursor is object to  #cursur execute execute the sql query 
    cursor.execute('SELECT * FROM students') # execute the query to fetch all students
    rows = cursor.fetchall()  # fetchall() fetch the all rows from result in query running 
    result=[]
    for row in rows:
        result.append({
            'id':row[0],
            'name':row[1],
            'course':row[2]
        })
    cursor.close()
    return result 
     
#get single student 
@app.get('/students/{id}')
def get_single_student(id :int):
    try:
        cursor=connection.cursor()
        cursor.execute('SELECT * FROM students WHERE id=%s',(id,))
        row=cursor.fetchone()
        cursor.close()
        return {
            'id':row[0],
            'name':row[1],
            'course':row[2]
        }
    except :
        raise HTTPException(status_code=404,detail='ID not found')
      
#Create a student record 
      
@app.post('/students')
def create_student_record(student : Student):
    try:
        cursor=connection.cursor()
        cursor.execute('INSERT INTO students VALUES(%s,%s,%s)',(student.id,student.name,student.course))
        connection.commit()
        cursor.close()
        return HTTPException(status_code=201,detail="student Record Successfully Created")
    except psycopg2.IntegrityError:
        connection.rollback() #rollback is usefor 
        cursor.close()
        return  HTTPException(status_code=400,detail='ID already Exiest')
    
    
#what is diffarnce between patch and put 

#update student record 
@app.put('/students/{id}')
def upadate_student_record(id : int,student : Student):
    try:
        cursor=connection.cursor()
        cursor.execute('UPDATE students SET id=%s,name=%s,course=%s WHERE id=%s',(student.id,student.name,student.course,id))
        if(cursor.rowcount==0):
            cursor.close()
            raise HTTPException(status_code=404,detail="Id is not exeiest")
        connection.commit()
        cursor.close()
        return HTTPException(status_code=201,detail="student Record Successfully Update")
    except psycopg2.IntegrityError:
            connection.rollback() #rollback is usefor 
            cursor.close()
            return  HTTPException(status_code=400,detail='ID already Exiest')
    
#
@app.patch('/students/{id}')
def Partialy_update(id : int,student :Student):
    cursor=connection.cursor()
    try:
        if(student.id !=None):
            cursor.execute('UPDATE students SET id=%s, WHERE id=%s',(student.id,id))
        if(student.name !=None):
            cursor.execute('UPDATE students SET name=%s, WHERE id=%s',(student.name,id))
        if(student.course !=None):
            cursor.execute('UPDATE students SET course=%s, WHERE id=%s',(student.course,id))
        if(cursor.rowcount==0):
            cursor.close()
            raise HTTPException(status_code=404,detail="Id is not exeiest")
        connection.commit()
        cursor.close()
        return HTTPException(status_code=201,detail="student Record Successfully Update")
            
            
    except psycopg2.IntegrityError:
        connection.rollback() #rollback is usefor 
        cursor.close()
        return  HTTPException(status_code=400,detail='ID already Exiest')


# Delete student record
@app.delete('/students/{id}')
def delete_student_record(id: int):
    try:
        cursor = connection.cursor()
        cursor.execute('DELETE FROM students WHERE id=%s',(id,))
        if cursor.rowcount == 0:
            cursor.close()
            raise HTTPException(status_code=404,detail="Student ID not found")
        connection.commit()
        cursor.close()
        return HTTPException(status_code=201,detail="student Record Successfully deleted")

    except HTTPException:
        connection.rollback()
        cursor.close()
        raise HTTPException(status_code=500, detail="ID not valid")   
        
        
        
        
    
    
    










    
# '''# crud operation
#  c-> 


# # r->read 
# GET->/student



#what happen when api call is happen 
#https status code are assked must in interview 







#map filter and reduce method all information