from flask import request, render_template, redirect, url_for, Blueprint # Importe Blueprint
from models.usuario_model import *
from models.conexao import engine # Adicione esta importação se não estiver no 'conexao.py'

# Crie um Blueprint
usuario_bp = Blueprint('usuario', __name__, url_prefix='/usuario') 

# Criando a sessão para interagir com o banco de dados
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# rotas - Agora use @usuario_bp.route
@usuario_bp.route("/inserir")
def inserir():
 return render_template("usuario/create.html")

@usuario_bp.route("/create", methods=['POST'])
def create():
 if request.method == 'POST':
 # Captura os dados enviados pelo formulário
    nome = request.form['nome']
    login = request.form['login']
    senha = request.form['senha']
    email = request.form['email']
    telefone = request.form['telefone']
 # Cria um novo usuário
    new_user = Usuario(nome=nome,login=login,senha=senha, email=email,telefone=telefone)
    db = SessionLocal()
    db.add(new_user)
    db.commit()
 return redirect(url_for('usuario.lista')) # Note que 'lista' agora pertence ao Blueprint 'usuario'

@usuario_bp.route("/list")
def lista():
 return "Aqui a lista de usuários cadastrados"