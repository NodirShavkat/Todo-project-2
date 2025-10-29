# main.py
from service import (login, register, logout, add_todo, update_admin_role, 
                     get_user_todos, get_todos, update_todo, delete_todo)
from db import insert_admin
from models import UserRole
from python_logging import logger

def login_page():
    username = input('Username : ')
    password = input('Password : ')
    logger.info(f'Login attempt: username={username}')
    
    response = login(username,password)
    logger.info(f'Login response: {response}')
    print(response)
    
def register_page():
    username = input('Username : ')
    password = input('Password : ')
    email = input('Email : ')
    logger.info(f'New user registration: username={username}')

    response = register(username, password, email)
    logger.info(f'Registration response: {response}')
    print(response)

def logout_page():
    logger.info("User logging out.")

    response = logout()
    logger.info(f'Logout response: {response}')
    print(response)

def add_todo_page():
    title = input('Title : ')
    description = input('Description : ')
    logger.info(f'Adding new todo: title={title}')
    
    response = add_todo(title,description)
    logger.info(f'Add todo response: {response}')
    print(response)

def get_todos_page():
    logger.info("Fetching all todos.")
    
    response = get_todos()
    logger.info(f"Todos retrieved")
    print(response)

def update_todo_page():
    todo_id = input('Todo id: ')
    title = input('Title: ') 
    description = input('Description: ') 
    todo_type = input('Todo type: ') 
    user_id = input('User id: ')

    logger.info(f'Updating todo: id={todo_id}')
    response = update_todo(todo_id, title, description, todo_type, user_id)
    logger.info(f'Update todo response: {response}')
    print(response)
    
def delete_todo_page():
    todo_id = input('Todo id: ')
    logger.info(f'Deleting todo: id={todo_id}')

    response = delete_todo(todo_id)
    logger.info(f'Delete todo response: {response}')
    print(response)

def update_role_page():
    logger.info('Updating admin role.')
    
    response = update_admin_role()
    logger.info(f'Updating role response: {response}')
    print(response)

def get_user_todos_page():
    user_id = int(input('USER ID: '))
    logger.info(f'Fetching todos for user_id={user_id}')

    response = get_user_todos(user_id)
    logger.info(f'Get user todos')
    print(response)

def add_admin_page():
    response = insert_admin(input('Username: '), input('Password: '))
    logger.info(f'Add admin response: {response}')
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
    logger.info('Application started.')
    while True:
        choice = menu()
        logger.info(f'User selected: {choice}')
        try:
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
                logger.info('Application exited by user.')
                break
                
            else:
                logger.warning(f"Invalid choice entered: {choice}")
                print('Invalid choice')
                continue
        except Exception as e:
            logger.error(f'Error occurred: {e}')
                    
if __name__ == '__main__':
    run()
    