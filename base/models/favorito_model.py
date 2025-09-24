from config.mysqlconnection import connectToMySQL
from flask import flash
from dotenv import load_dotenv
import os

load_dotenv()
db = os.getenv("MYSQL_DB")


class Favorito:
    @classmethod
    def remover_favorito(cls, usuario_id, cita_id):
        query = 'DELETE FROM favoritos WHERE usuario_id = %(usuario_id)s AND cita_id = %(cita_id)s;'
        data = {'usuario_id': usuario_id, 'cita_id': cita_id}
        connectToMySQL(db).query_db(query, data)
        flash('Cita removida de favoritos.', 'info')
    @classmethod
    def agregar_favorito(cls, usuario_id, cita_id):
        # Verifica si ya existe el favorito
        query_check = 'SELECT * FROM favoritos WHERE usuario_id = %(usuario_id)s AND cita_id = %(cita_id)s;'
        data = {'usuario_id': usuario_id, 'cita_id': cita_id}
        existe = connectToMySQL(db).query_db(query_check, data)
        if existe:
            flash('Esta cita ya está en tus favoritos.', 'info')
            return False
        # Si no existe, lo agrega
        query_insert = 'INSERT INTO favoritos (usuario_id, cita_id) VALUES (%(usuario_id)s, %(cita_id)s);'
        connectToMySQL(db).query_db(query_insert, data)
        flash('Cita agregada a favoritos.', 'success')
        return True
    @classmethod
    def obtener_citas_favoritas_usuario(cls, usuario_id):
        # Devuelve una lista de citas favoritas completas del usuario
        query = '''
        SELECT c.* FROM favoritos f
        JOIN citas c ON f.cita_id = c.id
        WHERE f.usuario_id = %(usuario_id)s;
        '''
        data = {'usuario_id': usuario_id}
        resultados = connectToMySQL(db).query_db(query, data)
        return resultados if resultados else []

