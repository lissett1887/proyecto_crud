#server.py

from base import create_app

app = create_app()

#punto de entrada principal de la aplicacion flask
#crea la instancia de la app y la ejecuta

if __name__ == '__main__':
    #ejecuta la aplicacion en modo debug para desarrollo
    app.run(port=5012, debug=True)


    #en el port coloquen 5000 + el numero de lista