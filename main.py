from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session 
from models import BookCreate, BookResponse, AuthorCreate, AuthorResponse, MemberCreate, MemberResponse, LoanCreate, LoanResponse
from database import sessionLocal, Book, Author as AuthorTable, Member as MemberTable, Loan as LoanTable

app = FastAPI()

def get_db():
    try:
        db = sessionLocal()
        yield db
    finally:
        db.close()

@app.get("/get_books", response_model=list[BookResponse])
def getbooks(db: Session = Depends(get_db)):
    return db.query(Book).all()
    
@app.post("/add_book", response_model=BookResponse)
def addbook(book: BookCreate, db: Session = Depends(get_db)):
    new_book = Book(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

@app.put("/update_book/{id}", response_model=BookResponse)
def updatebook(id: int, book: BookCreate, db: Session = Depends(get_db)):
    bookrecord = db.query(Book).filter(Book.id == id).first()
    if bookrecord:
        for key, value in book.model_dump().items():
            setattr(bookrecord, key, value)
        db.commit()
        db.refresh(bookrecord)
        return bookrecord
    else:
        raise HTTPException(status_code=404, detail="Can't Find the book ")

@app.delete('/delete_by_ID/{id}')
def delete(id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == id).first()
    if book: 
        db.delete(book)
        db.commit()
        return book
    else:
        raise HTTPException(status_code=404, detail='Book Not Found')

@app.get('/get_Authors', response_model=list[AuthorResponse])
def getAuthors(db: Session = Depends(get_db)):
    author = db.query(AuthorTable).all()
    return author

@app.post('/add_Author', response_model=AuthorResponse)
def addAuthor(author: AuthorCreate, db: Session = Depends(get_db)):
    new_author = AuthorTable(**author.model_dump())
    db.add(new_author)
    db.commit()
    db.refresh(new_author)
    return new_author

@app.delete("/delete_Author/{id}")
def deleteAuthor(id: int, db: Session = Depends(get_db)):
    authtoDelete = db.query(AuthorTable).filter(AuthorTable.id == id).first()
    if authtoDelete:
        db.delete(authtoDelete)
        db.commit()
        return authtoDelete
    else:
        raise HTTPException(status_code=404, detail="Author Not Found")

@app.get("/get_Members", response_model=list[MemberResponse])
def getMembers(db: Session = Depends(get_db)):
    return db.query(MemberTable).all()

@app.post("/add_Member", response_model=MemberResponse)
def addMember(member: MemberCreate, db: Session = Depends(get_db)):
    new_member = MemberTable(**member.model_dump())
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    return new_member

@app.delete("/delete_Member/{id}")
def deleteMember(id: int, db: Session = Depends(get_db)):
    member = db.query(MemberTable).filter(MemberTable.id == id).first()
    if member:
        db.delete(member)
        db.commit()
        return member
    else:
        raise HTTPException(status_code=404, detail="Member Not Found")

@app.get("/get_Loans", response_model=list[LoanResponse])
def getLoans(db: Session = Depends(get_db)):
    return db.query(LoanTable).all()

@app.post("/add_Loan", response_model=LoanResponse)
def addLoan(loan: LoanCreate, db: Session = Depends(get_db)):
    new_loan = LoanTable(**loan.model_dump())
    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)
    return new_loan

@app.delete("/delete_Loan/{id}")
def deleteLoan(id: int, db: Session = Depends(get_db)):
    loan = db.query(LoanTable).filter(LoanTable.id == id).first()
    if loan:
        db.delete(loan)
        db.commit()
        return loan
    else:
        raise HTTPException(status_code=404, detail="Loan Not Found")
