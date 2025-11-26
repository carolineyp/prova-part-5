from flask import Flask

app = Flask(__name__)

# 1. Importe o Blueprint e NÃO use 'import *'
from controllers.usuario_controller import usuario_bp 

# 2. Registre o Blueprint
app.register_blueprint(usuario_bp)

# Você pode adicionar rotas raiz aqui, se necessário.

if __name__ == "__main__":
    app.run(debug=True) # Adicionar debug=True é sempre bom