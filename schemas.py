from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    details: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True


class Staff(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None


class ReadStaff(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None


class ReadCourses(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class Classes(BaseModel):
    course_id: Optional[int]=None
    staff_id: Optional[int]=None
    time: Optional[str]=None
    location: Optional[str]=None


class ReadClasses(BaseModel):
    course_id: Optional[int]=None
    staff_id: Optional[int]=None
    time: Optional[str]=None
    location: Optional[str]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    class_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    class_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Grades(BaseModel):
    enrollment_id: Optional[int]=None
    grade: Optional[str]=None


class ReadGrades(BaseModel):
    enrollment_id: Optional[int]=None
    grade: Optional[str]=None
    class Config:
        from_attributes = True


