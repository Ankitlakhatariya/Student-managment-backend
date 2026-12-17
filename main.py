from fastapi import FastAPI
import psycopg2



app=FastAPI()

connection=psycopg2.connect(
    host='localhost',
    port='5433',
    database='postgres',
    user='postgres',
    password='Ankit@8865',
    
    
    
)




  # Client is a browser and uvicorn is softwear server both run on single local machine so url is   http://127.0.0.1:8000  
# @app.get('/users')
# def get_users(): 
#     return {'message':'Welcome'}  
# # what is the use of raload option


# get all student data 
@app.get('/students') # cursor is object to  
#cursur execute execute the sql query 
def get_all_students():
    cursor=connection.cursor() # cursor is object to  #cursur execute execute the sql query 
    cursor.execute('SELECT * FROM students') # execute the query to fetch all students
    rows = cursor.fetchall()  # fetchall() fetch the all rows from result in query running 
    return rows
    result=[]
    for row in rows:
        result.append({
            'id':row[0],
            'name':row[1],
            'course':row[2]
        })
    return result 


    
# '''# crud operation
#  c-> 


# # r->read 
# GET->/student



