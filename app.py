from operator import or_
from sqlite3 import IntegrityError
from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from datetime import datetime, timezone

from model import Session
from model.cliente import Cliente
from schemas import *
from flask_cors import CORS

from schemas.cliente import ClientesBuscaSchema

info = Info(title="API - Controle de clientes", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

# definindo tags
home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
cliente_tag = Tag(name="Cliente", description="Adição, visualização e remoção de clientes à base de dados")

@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação.
    """
    return redirect('/openapi')


@app.post('/cliente', tags=[cliente_tag],
          responses={"200": ClienteViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_cliente(form: ClienteSchema):
    """Adiciona um novo cliente à base de dados

    Retorna uma representação dos clientes
    """
    if len(form.cpf) != 14:
        error_msg = "CPF inválido! O CPF deve ter 14 caracteres (incluindo pontos e hífen)."
        return {"message": error_msg}, 400
    
    cliente = Cliente(
        nome = form.nome,
        cpf = form.cpf,
        cep = form.cep,
        endereco = form.endereco,
        numero = form.numero,
        complemento = form.complemento,
        bairro = form.bairro,
        cidade = form.cidade,
        uf = form.uf)
    
    try:
        # criando conexão com a base
        session = Session()
        # adicionando cliente
        session.add(cliente)
        
        # efetivando o camando de adição de um novo cliente na tabela
        session.commit()
        return apresenta_cliente(cliente), 200
    except IntegrityError as e:
            # como a duplicidade do CPF é a provável razão do IntegrityError
            error_msg = "Cliente de mesmo CPF já salvo na base :/"
            return {"message": error_msg}, 409
    except Exception as e:
        # caso um erro fora do previsto
        error_msg = "Não foi possível salvar o novo cliente :/"
        return {"message": error_msg}, 400
    

@app.get('/clientes', tags=[cliente_tag],
         responses={"200": ListagemClientesSchema, "404": ErrorSchema})
def get_clientes(query: ClientesBuscaSchema):
    """Faz a busca por todos os clientes cadastrados

    Retorna uma representação da listagem de clientes.
    """
    cliente_termo = query.termo
    # criando conexão com a base
    session = Session()
    # fazendo a busca
    clientes = session.query(Cliente).filter(
        or_(
            Cliente.nome.ilike(f"%{cliente_termo}%"),
            Cliente.cpf.ilike(f"%{cliente_termo}%")
        )
    ).all()

    if not clientes:
        # se não há clientes cadastrados
        return {"clientes": []}, 200
    else:
        # retorna a representação do cliente
        #print(clientes)
        return apresenta_clientes(clientes), 200


@app.get('/cliente', tags=[cliente_tag],
         responses={"200": ClienteViewSchema, "404": ErrorSchema})
def get_cliente(query: ClienteBuscaSchema):
    """Faz a busca por um cliente a partir do id do cliente

    Retorna uma representação dos clientes
    """
    cliente_id = query.id
    # criando conexão com a base
    session = Session()
    # fazendo a busca
    cliente = session.query(Cliente).filter(Cliente.id == cliente_id).first()

    if not cliente:
        error_msg = "Nenhum cliente encontrado na base :/"
        return {"message": error_msg}, 404
    else:
        return apresenta_cliente(cliente), 200


@app.put('/cliente/<int:id>', tags=[cliente_tag],
         responses={"200": ClienteViewSchema, "404": ErrorSchema})
def atualiza_cliente(path: ClientePathAtualizaSchema, form: ClienteAtualizaSchema):
    """Atualiza um cliente a partir do id do cliente

    Retorna uma representação dos clientes
    """

    cliente_id = path.id

    # criando conexão com a base
    session = Session()
    # fazendo a busca
    cliente = session.query(Cliente).filter(Cliente.id == cliente_id).first()

    if not cliente:
        # se o cliente não foi encontrado
        error_msg = "Cliente não encontrado na base :/"
        return {"message": error_msg}, 404
    else:

        try:
            # Atualiza os campos
            cliente.nome = form.nome
            cliente.cpf = form.cpf
            cliente.cep = form.cep
            cliente.endereco = form.endereco
            cliente.numero = form.numero
            cliente.complemento = form.complemento
            cliente.bairro = form.bairro
            cliente.cidade = form.cidade
            cliente.uf = form.uf
            session.commit()
            return apresenta_cliente(cliente), 200
        except IntegrityError as e:
            # como a duplicidade do CPF é a provável razão do IntegrityError
            error_msg = "Cliente de mesmo CPF já salvo na base :/"
            return {"message": error_msg}, 409
        except Exception as e:
            error_msg = "Não foi possível atualizar o cliente :/"
            return {"message": error_msg}, 400
    

@app.delete('/cliente', tags=[cliente_tag],
            responses={"200": ClienteDelSchema, "404": ErrorSchema})
def del_cliente(query: ClienteBuscaSchema):
    """Deleta um cliente a partir do id do cliente informado

    Retorna uma mensagem de confirmação da remoção.
    """
    cliente_id = query.id
    print(cliente_id)
    # criando conexão com a base
    session = Session()
    # fazendo a remoção
    count = session.query(Cliente).filter(Cliente.id == cliente_id).delete()
    session.commit()

    if count:
        # retorna a representação da mensagem de confirmação
        return {"message": "Cliente removido", "id": cliente_id}
    else:
        # se o cliente não foi encontrado
        error_msg = "Cliente não encontrado na base :/"
        return {"message": error_msg}, 404