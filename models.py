from pydantic import BaseModel
from datetime import date

# Book
class BookCreate(BaseModel):
    title:str
    author_id:int
    genre:str

class BookResponse(BookCreate):
    id:int
    is_available:bool
    class Config:
        from_attributes:True

# Author
class AuthorCreate(BaseModel):
    name:str
    bio:str

class AuthorResponse(AuthorCreate):
    id:int
    class Config:
        from_attributes:True
# Member
class MemberCreate(BaseModel):
    name:str
    email:str
    joinDate:date

class MemberResponse(MemberCreate):
    id:int
    class Config:
        from_attributes:True

# Loan
class LoanCreate(BaseModel):
    book_id:int
    member_id:str
    loan_date:date
    return_date:date

class LoanResponse(LoanCreate):
    id:int
    class Config:
        from_attributes:True


