#base/models/cita_model.py

#modelo de Cita
#encapsulamos la logica de las citas y favoritos en la base de datos.

from config.mysqlconnection import connectToMySQL
from flask import flash, session

class Cita:
    db = "proyecto_crud"

    def __init__(self, data):
        #construtor : inicialización de los atributos de la clase
        self.id = data['id']
        self.cita = data['cita']
        self.autor_id = data['autor_id']
        self.creado_en = data['creado_en']
        self.actualizado_en = data['actualizado_en']

    @classmethod
    def obtener_citas_usuarios(cls, usuario_id):
        #obtener todas las citas creadas por un usuario
        query = "SELECT * FROM citas WHERE autor_id = %(usuario_id)s;"
        data = {'usuario_id': usuario_id}
        resultado = connectToMySQL(cls.db).query_db(query, data)
        citas = []
        for row in resultado:
            citas.append(cls(row))
        return citas

    @classmethod
    def guardar_cita(cls, data):
        #guardar una nueva cita en la base de datos
        query = "INSERT INTO citas (cita, autor_id) VALUES (%(cita)s, %(autor_id)s);"
        resultado = connectToMySQL(cls.db).query_db(query, data)
        return resultado

    @classmethod
    def obtener_por_id(cls, cita_id):
        #busca una cita por su id
        query = "SELECT * FROM citas WHERE id = %(id)s;"
        data = {'id': cita_id}
        resultado = connectToMySQL(cls.db).query_db(query, data)
        if not resultado:
            return None
        return cls(resultado[0])

    @classmethod
    def obtener_todas(cls):
        #obtiene todas las citas de base de datos.
        query = "SELECT * FROM citas;"
        resultado = connectToMySQL(cls.db).query_db(query)
        citas = []
        for row in resultado:
            citas.append(cls(row))
        return citas

    @classmethod
    def actualizar_cita(cls, data):
        #actualiza los datos de una cita existente
        # Asegura que el campo id esté presente y correcto
        data_dict = dict(data)
        if 'id' not in data_dict and 'cita_id' in data_dict:
            data_dict['id'] = data_dict['cita_id']
        query = "UPDATE citas SET cita = %(cita)s, actualizado_en = NOW() WHERE id = %(id)s;"
        resultado = connectToMySQL(cls.db).query_db(query, data_dict)

    @classmethod
    def eliminar_cita(cls, cita_id):
        #eliminar una cita por su id
        query = "DELETE FROM citas WHERE id = %(id)s;"
        data = {'id': cita_id}
        return  connectToMySQL(cls.db).query_db(query, data)

    @staticmethod
    def validar_cita(cita):
        #valida los datos del formulario de cita
        #DEvuelve True si es valido, False si no lo es
        is_valid = True
        if len(cita['cita']) < 5:
            flash("La cita debe tener al menos 5 caracteres.", 'alerta')
            is_valid = False
        return is_valid