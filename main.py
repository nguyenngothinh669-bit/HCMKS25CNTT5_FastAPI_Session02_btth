from fastapi import FastAPI 

app = FastAPI (
    title="Mini API Khóa học",
    description="API quản lý danh sách khóa học cho trung tâm đào tạo",
    version="1.0.0"
) 

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
] 

@app.get("/health") 
def health_check(): 
    return {
         "message": "API is running"
    } 
    
@app.get("/courses")
def get_all_courses():
    return {
        "message": "Danh sách khóa học",
        "total": len(courses),
        "data": courses
    } 
    
@app.get("/courses/{courses_id}") 
def get_courses_by_id(courses_id: int): 
    if courses_id <= 0: 
        raise HTTPException(
            status_code=400,
            detail="course_id không hợp lệ. Vui lòng nhập số nguyên lớn hơn 0."
        ) 
        
    for course in courses:
        if course["id"] == course_id: 
            return {
                "message": "Chi tiết khóa học",
                "data": course
            }  
            
    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy khóa học với ID = {course_id}"
    ) 
    
    