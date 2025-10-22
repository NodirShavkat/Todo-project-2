# main.py
from service import (login, register, logout, add_todo, update_admin_role, 
                     get_user_todos, get_todos, update_todo, delete_todo)
from db import insert_admin
from models import UserRole

def login_page():
    username = input('Username : ')
    password = input('Password : ')
    response = login(username,password)
    print(response)
    
def register_page():
    username = input('Username : ')
    password = input('Password : ')
    email = input('Email : ')
    response = register(username, password, email)
    print(response)

def logout_page():
    response = logout()
    print(response)

def add_todo_page():
    title = input('Title : ')
    description = input('Description : ')
    response = add_todo(title,description)
    print(response)

def get_todos_page():
    response = get_todos()
    print(response)

def update_todo_page():
    todo_id = input('Todo id: ')
    title = input('Title: ') 
    description = input('Description: ') 
    todo_type = input('Todo type: ') 
    user_id = input('User id: ')

    response = update_todo(todo_id, title, description, todo_type, user_id)
    print(response)
    
def delete_todo_page():
    todo_id = input('Todo id: ')
    response = delete_todo(todo_id)
    print(response)

def update_role_page():
    response = update_admin_role()
    print(response)

def get_user_todos_page():
    user_id = int(input('USER ID: '))
    response = get_user_todos(user_id)
    print(response)

def add_admin_page():
    response = insert_admin(input('Username: '), input('Password: '))
    print(response)

def menu():
    print("""
          Login     => 1
          Register  => 2
          Logout    => 3
          Todo Add       => 4
          Get todos      => 41
          Update todo    => 42
          Delete todo    => 43
          Update Role    => 5
          Get User Todos => 6
          Add Admin      => 7
          Exit      => q 
          """)
    return input("?:")

def run():
    while True:
        choice = menu()
        if choice == '1':
            login_page()
            
        elif choice == '2':
            register_page()
            
        elif choice == '3':
            logout_page()
            
        elif choice == '4':
            add_todo_page()
        
        # get_todos_page update_todo_page delete_todo_page  
        elif choice == '41':
            get_todos_page()
        
        elif choice == '42':
            update_todo_page()
        
        elif choice == '43':
            delete_todo_page()
        
        elif choice == '5':
            update_role_page()
            
        elif choice == '6':
            get_user_todos_page()

        elif choice == '7':
            add_admin_page()
            
        elif choice == 'q':
            break
            
        else:
            print('Invalid choice')
            continue
                    
if __name__ == '__main__':
    run()
    