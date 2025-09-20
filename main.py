from fasthtml.common import *
from classes.Pages import Pages
from classes.DBManager import DBManager
import psycopg2
from psycopg2 import sql
from passlib.context import CryptContext
from functools import wraps
import os
# from fasthtml.common import Context


# Configuração do banco (lendo das variáveis de ambiente)
DB_HOST = os.environ.get("DB_HOST", "localhost")         # Default localhost se não definida
DB_NAME = os.environ.get("DB_NAME", "postgres")
DB_USER = os.environ.get("DB_USER", "postgres")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "postgres")


# session=Session()
pages=Pages()
db_manager=DBManager(db_host=DB_HOST,db_name=DB_NAME,db_user=DB_USER,db_password=DB_PASSWORD)
table_string='''
        CREATE TABLE IF NOT EXISTS usuarios (
            id SERIAL PRIMARY KEY,
            UserName TEXT NOT NULL,
            Password TEXT NOT NULL,
            UserLevel TEXT NOT NULL,
            Email TEXT NOT NULL
        )
    '''
db_manager.init_db_table(table_string)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
app, rt = fast_app(live=True, debug=True)

# Serve arquivos estáticos a partir da pasta '/CssFiles'
app.mount("/CssFiles", StaticFiles(directory="/usr/src/app/CssFiles"), name="css")

@rt("/")
def home(): 
    page= pages.getHomePage()
    print("redirecionado a pagina de login do usuário")
    return page

@rt("/criarUsuario")
def pagina_criacao_usuario(): 
    page= pages.getCreateUserPage()
    print("redirecionado a pagina de criação de usuário")
    return page

@rt("/insereUserDb")
def criar_usuario(username: str = "", password: str = "", userLevel: str = "",email: str = ""):
    
    err=db_manager.insert_user_db(username,pwd_context.hash(password),userLevel,email)
    print("criando usuario:",err)
    if err is None:
        # Em caso de sucesso, exibe um popup e redireciona
        return Div(
            Script("alert('Usuário criado com sucesso!'); window.location.href='/'")
        )
    else:
        # Em caso de erro, permanece e exibe mensagem
        return Div(
            Script("alert('Erro ao criar usuario'); window.location.href='/criarUsuario'")
        )

def basic_auth(f):
    @wraps(f)
    def wrapper(session, *args, **kwargs):
        print("Session data:", session) 
        print("WHAPPER")
        if "auth" not in session:
            return Response('Not Authorized', status_code=401)
        return f(session, *args, **kwargs)
    return wrapper

@rt("/inicialPage")
# @basic_auth
def get(session):
    print("Usuário logado:", session["auth"],session)
    return pages.get_inicial_page(session["auth"])

@rt("/validaUser")
def ValidaUser(session,username: str = "",password: str = ""):
    hashed_password,err=db_manager.select_user_db(username)
    print("resultado query:",err,hashed_password)
    if (err is None) and (hashed_password is not None):
        check_password=pwd_context.verify(password, hashed_password[1])
        print("senha correta: ",check_password)
        if check_password:
            session['auth'] = username
            print(session['auth'],session)
            return Response(status_code=302, headers={"Location": "/inicialPage"})
        else:
            # Em caso de erro, permanece e exibe mensagem
            return Div(
                Script("alert('Senha invalida'); window.location.href='/'")
            )
    elif(err is None) and (hashed_password is None):
        return Div(
                Script("alert('User não encontrado'); window.location.href='/'")
            )
    elif err is not None:
        return Div(
                Script("alert('Erro ao requerir usuario no DB'); window.location.href='/'")
            )

serve(port=5000)
