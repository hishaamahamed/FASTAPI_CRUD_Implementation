
from sqlalchemy import Column,Integer,String,Date,create_engine,Boolean
from sqlalchemy.orm import sessionmaker,DeclarativeBase

url='sqlite:///./LibraryData.db'

engine=create_engine(url)
sessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = 'Books'
    id=Column(Integer,primary_key=True,auto_increment=True,index=True)
    title=Column(String)
    author_id=Column(Integer)
    genre=Column(String)
    is_available=Column(Boolean,default=True)

class Author(Base):
    __tablename__ = 'Authors'
    id=Column(Integer,primary_key=True,auto_increment=True,index=True)
    name=Column(String)
    bio=Column(String)

class Member(Base):
    __tablename__ = 'Members'
    id=Column(Integer,primary_key=True,auto_increment=True,index=True)
    name=Column(String)
    email=Column(String)
    joinDate=Column(Date)

class Loan(Base):
    __tablename__ = 'Loans'
    id=Column(Integer,primary_key=True,auto_increment=True,index=True)
    book_id=Column(Integer)
    member_id=Column(Integer)
    loan_date=Column(Date)
    return_date=Column(Date)



Base.metadata.create_all(bind=engine)