# service.py
from session import Session
from utils import Response, match_password,validate_user, hash_password,login_required,is_admin
from db import cur, commit
from models import User, UserRole, TodoType
from serializers import UserRegister

session = Session()

def login(username : str, password : str):
    user = session.check_session()
    if user:
        return Response('You already logged in' , 404)
    
    get_user_by_username = '''select * from todo.users where username = %s;'''
    cur.execute(get_user_by_username,(username,))
    
    user_data = cur.fetchone()
    if not user_data:
        return Response('User not found',404)
    
    user = User.from_tuple(user_data)
    
    if not match_password(password,user.password):
        return Response('Password wrong',404)
    
    session.add_session(user)
    return Response('You successfully logged in.')
    
@commit
def register(username : str | None = None, password : str | None = None,email : str | None = None):
    dto = UserRegister(username,password)
    validate_user(dto)
    get_user_by_username = '''select * from todo.users where username = %s;'''
    cur.execute(get_user_by_username,(username,))
    user_data = cur.fetchone()
    if user_data:
        return Response(message='User already exists',status_code=404)
    
    insert_user_query = '''insert into todo.users(username,password,email,role)
        values (%s,%s,%s,%s);
    '''
    
    data = (dto.username,hash_password(dto.password),email, UserRole.USER.value)
    cur.execute(insert_user_query,data)
    return Response('User created',201)

def logout():
    if session.session:
        session.session = None
        return Response('You logged out !',204)
    
    return Response('You must be login.',404)

@login_required
@is_admin
@commit         # CREATE
def add_todo(title : str, description : str | None = None ):
    user = session.session
    
    insert_todo_query = '''insert into TODO.todos(title,user_id,todo_type)
        values(%s,%s,%s);
    '''
    
    cur.execute(insert_todo_query,(title,user.id,TodoType.PERSONAL.value ))
    return Response('Todo inserted',201)

# 3) ToDo ning CRUD ini qilib kelish  
# READ
@login_required 
def get_todos():
    '''Barcha todolarni chiqaradi'''
    get_todos_query = '''SELECT * FROM TODO.TODOS;'''
    cur.execute(get_todos_query)
    todos = cur.fetchall()
    for todo in todos:
        print(todo)

    return Response('Printed all todos', 202)

# UPDATE 
@login_required
@is_admin
@commit
def update_todo(todo_id, title, description, todo_type, user_id):
    update_todo_query = '''
    UPDATE TODO.todos 
    SET title = %s, description = %s, todo_type = %s, user_id = %s
    WHERE ID = %s;'''
    data = (title, description, todo_type, user_id, todo_id)
    cur.execute(update_todo_query, data)
    return Response('Todo updated', 202)

# DELETE
@login_required
@is_admin
@commit 
def delete_todo(todo_id):
    delete_todo_query = '''DELETE FROM TODO.TODOS WHERE ID = %s;'''
    cur.execute(delete_todo_query, (todo_id,))
    return Response('Todo deleted', 202)

# 1) Role ni main.py ga qo'yib yuboramiz menu sifatida.
def role_menu():
    while True:
        role = input('''
                User  => 1
                Admin => 2
    >>>''')
        if role == '1':
            return UserRole.USER.value
        elif role == '2':
            return UserRole.ADMIN.value
        else:
            print('Invalid choise')
            continue

@login_required
@is_admin
@commit
def update_admin_role():
    all_users_query = '''SELECT id, username, role, email FROM TODO.users;'''
    cur.execute(all_users_query)
    users = cur.fetchall()
    for user in users:
        print(user)

    user_id = int(input('USER ID: '))
    role = role_menu()

    update_user_role_query = '''update TODO.users set role = %s where id = %s; '''
    cur.execute(update_user_role_query,(role, user_id))
    return Response('User updated', 202)
    
@login_required 
def get_user_todos(user_id):
    '''2) service.py -> get_user_todos() ni logikasi: user_id ni tanla deydi, 
    user_id ni tanlasak, o'sha userning hamma todolari chiqib kelishi kerak'''
    get_user_todos_query = '''SELECT * FROM TODO.TODOS WHERE USER_ID=%s;'''
    cur.execute(get_user_todos_query, (user_id,))
    
    todos = cur.fetchall()
    for todo in todos:
        print(todo)

    return Response('Printed all todo of user', 202)
