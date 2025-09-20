import psycopg2
from psycopg2 import sql
import os


class DBManager():
    def __init__(self, db_host, db_name,db_user,db_password):
        print("Criando",db_host, db_name,db_user,db_password)
        self.db_host=db_host
        self.db_name=db_name
        self.db_user=db_user
        self.db_password=db_password

    
    def init_db_table(self,table_query):
        print("CONECTABDO: ",self.db_host, self.db_name,self.db_user,self.db_password)
        self.conn=psycopg2.connect(
            host=self.db_host, dbname=self.db_name, user=self.db_user, password=self.db_password
        )
        print("INICIANDO: ",self.db_host, self.db_name,self.db_user,self.db_password)
        cur = self.conn.cursor()
        cur.execute(table_query)
        self.conn.commit()
        self.conn.close()

    def insert_user_db(self,username, password,userLevel,email):
        print(username,password,userLevel)
        err=None
        try:
            self.conn=psycopg2.connect(
            host=self.db_host, dbname=self.db_name, user=self.db_user, password=self.db_password
            )
            print(self.conn)
            cur = self.conn.cursor()
            cur.execute("INSERT INTO usuarios (UserName,Password,UserLevel,Email) VALUES (%s, %s, %s,%s)", (username, password,userLevel,email))
            self.conn.commit()
            self.conn.close()
        except Exception as e:
            err=f"Erro ao criar usuário: {e}"
            return f"Erro ao criar usuário: {e}"
        return err
    
    def select_user_db(self,username):
        print("Selecionando usuário:", username)
        err = None
        result = None
        try:
            # Conectar ao banco
            self.conn = psycopg2.connect(
                host=self.db_host,
                dbname=self.db_name,
                user=self.db_user,
                password=self.db_password
            )
            cur = self.conn.cursor()

            # Executar a query
            cur.execute("SELECT UserName, Password FROM usuarios WHERE UserName = %s", (username,))
            result = cur.fetchone()

            # Fechar cursor e conexão
            cur.close()
            self.conn.close()

        except Exception as e:
            err = f"Erro ao verificar usuário: {e}"
        
        return result, err