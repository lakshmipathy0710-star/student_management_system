''''''
# '''
# DATABASE CREATION
# '''
import sqlite3 as sq
database=sq.connect('management.db')
curs=database.cursor()
query="""
create table student(
sid integer primary key AutoIncrement,
sname text not null,
phno integer unique not null check (length(phno)=10),
dob date not null,
gender varchar(2) not null,
address text not null,
photo blob not null
)
"""
curs.execute(query)

# '''
# FRONT END PAGE
# '''

import streamlit as st
# functions
def login():
    user_name=st.text_input('USER_NAME:')
    password=st.text_input('PASSWORD',type='password')
    login=st.button('LOGIN',type='primary')
    if login:
        if user_name=='admin' and password=='Admin@123':
            st.session_state.is_logged=True
            st.success('login successful')
            st.rerun()
#insertion
def add():
    name=st.text_input('enter your name:')
    phno =st.number_input('enter your phno',min_value=0)
    dob=st.date_input('choose the date:')
    gender=st.radio('choose your gender',['male','female'])
    address=st.text_area('enter your address')
    photo=st.file_uploader('upload your photo',type=['jpg','png','svg','img'])
    insert=st.button('INSERT',type='primary')
    if insert:
        query="insert into student (sname,phno,dob,gender,address,photo) values(?,?,?,?,?,?)"
        photo_in_binary=photo.read()
        curs.execute(query,(name,phno,dob,gender,address,photo_in_binary))
        database.commit()
#selection
def display():
    query="select * from student"
    data=curs.execute(query).fetchall()
    header=['SID','SNAME','PHNO','DOB','GENDER','ADDRESS','PHOTO']
    cols=st.columns(len(header)) # we need to pass number of columns
    for column_name,column in zip(header,cols):
        column.markdown(column_name)
    for row in data:
        c1,c2,c3,c4,c5,c6,c7=st.columns(7)
        c1.write(row[0])
        c2.write(row[1])
        c3.write(row[2])
        c4.write(row[3])
        c5.write(row[4])
        c6.write(row[5])
        c7.image(row[6])
#deletion
def remove():
    id=st.number_input('enter the id to delete:',min_value=0)
    delete=st.button('DELETE',type='primary')
    if delete:
        query = "delete from student where sid=?"
        curs.execute(query, (id,))
        database.commit()
#updation
def change_name():
    id = st.number_input('enter the id', min_value=0)
    new_name = st.text_input('enter new name:')
    upd = st.button('UPDATE', type='primary')
    if upd:
        query = "update student set sname= ? where sid=? "
        curs.execute(query, (new_name, id))
        database.commit()
def change_phno():
    id = st.number_input('enter the id', min_value=0)
    new_phno = st.number_input('enter new number:',min_value=0)
    upd = st.button('UPDATE', type='primary')
    if upd:
        query = "update student set phno= ? where sid=? "
        curs.execute(query, (new_phno, id))
        database.commit()
def change_dob():
    id = st.number_input('enter the id', min_value=0)
    new_dob = st.date_input('enter new dob:')
    upd = st.button('UPDATE', type='primary')
    if upd:
        query = "update student set dob= ? where sid=? "
        curs.execute(query, (new_dob, id))
        database.commit()
def change_address():
    id = st.number_input('enter the id', min_value=0)
    new_address = st.text_area('enter new address:')
    upd = st.button('UPDATE', type='primary')
    if upd:
        query = "update student set address= ? where sid=? "
        curs.execute(query, (new_address, id))
        database.commit()
def change_gender():
    id = st.number_input('enter the id', min_value=0)
    new_gender = st.radio('choose your new gender',['male','female'])
    upd = st.button('UPDATE', type='primary')
    if upd:
        query = "update student set gender= ? where sid=? "
        curs.execute(query, (new_gender, id))
        database.commit()
def change_photo():
    id = st.number_input('enter the id', min_value=0)
    new_photo = st.file_uploader('upload new photo:',type=['jpg','png','svg','img'])
    upd = st.button('UPDATE', type='primary')
    if upd:
        query = "update student set photo= ? where sid=? "
        photo_in_binary=new_photo.read()
        curs.execute(query, (photo_in_binary, id))
        database.commit()
def update():
    menu=['to change the name','to change the phno','to change the dob',
          'to change the gender','to change the address','to change the photo']
    op=st.selectbox('choose thing to update',menu)
    if op=='to change the name':
        change_name()
    elif op=='to change the phno':
        change_phno()
    elif op=='to change the dob':
        change_dob()
    elif op=='to change the address':
        change_address()
    elif op=='to change the gender':
        change_gender()
    elif op=='to change the photo':
        change_photo()
# we are creating the variable called is_logged in the session state
if 'is_logged' not in st.session_state:
    st.session_state.is_logged=False
# if is_logged is True then the below if condition will be executed
if st.session_state.is_logged:
    menu=['add a student','remove the student','update the student','display the students']
    option=st.radio('CHOOSE:',menu)
    if option=='add a student':
        add()
    elif option=='display the students':
        display()
    elif option=='remove the student':
        remove()
    else:
        update()
else:
    login()
