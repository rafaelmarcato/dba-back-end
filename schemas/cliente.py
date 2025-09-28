from pydantic import BaseModel,Field
from typing import Optional, List
from model.cliente import Cliente
from datetime import datetime

class ClienteSchema(BaseModel):
    """ Define como um novo cliente a ser inserido deve ser representado
    """
    nome: str = "Novo cliente"
    cpf: str = "999.999.999-99"
    cep: str = "14804-332"
    endereco: str = "Rua..."
    numero: str = "123"
    complemento: str = "Casa"
    bairro: str = "Bairro novo"
    cidade: str = "Cidade"
    uf: str = "SP" 

class ClienteAtualizaSchema(BaseModel):
    """ Define como um cliente a ser atualizado deve ser representado
    """
    nome: str = "Novo cliente"
    cpf: str = "999.999.999-99"
    cep: str = "14804-332"
    endereco: str = "Rua..."
    numero: str = "123"
    complemento: str = "Casa"
    bairro: str = "Bairro novo"
    cidade: str = "Cidade"
    uf: str = "SP" 

class ClientePathAtualizaSchema(BaseModel):
    """ Define como um cliente a ser atualizado deve ser encontrado
    """
    id: int = 1

class ClienteBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca. Que será
        feita apenas com base no id do cliente.
    """
    id: int = 1

class ClientesBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca. Que será
        feita com base no nome ou cpf do cliente. Em branco busca todos.
    """
    termo: str = ""

class ListagemClientesSchema(BaseModel):
    """ Define como uma listagem de clientes será retornada.
    """
    clientes:List[ClienteSchema]


def apresenta_clientes(clientes: List[Cliente]):
    """ Retorna uma representação do cliente seguindo o schema definido em
        ClienteViewSchema.
    """
    result = []
    for cliente in clientes:

        result.append({
            "id": cliente.id,
            "nome": cliente.nome,
            "cpf": cliente.cpf,
            "cep": cliente.cep,
            "endereco": cliente.endereco,
            "numero": cliente.numero,
            "complemento": cliente.complemento,
            "bairro": cliente.bairro,
            "cidade": cliente.cidade,
            "uf": cliente.uf,
            "data_criacao" :  cliente.data_criacao,
        })

    return {"clientes": result}


class ClienteViewSchema(BaseModel):
    """ Define como um cliente será retornado
    """
    id: int = 1
    nome: str = "Nova cliente"
    cpf: str = "999.999.999-99"
    cep: str = "14804-332"
    endereco: str = "Rua..."
    numero: str = "123"
    complemento: str = "Casa"
    bairro: str = "Bairro novo"
    cidade: str = "Cidade"
    uf: str = "SP" 
    data_criacao: Optional[datetime] = Field(
        default=None,
        example="2025-06-27T08:00:00"
    )

class ClienteDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição de remoção.
    """
    mesage: str
    nome: str

def apresenta_cliente(cliente: Cliente):
    """ Retorna uma representação do cliente seguindo o schema definido em ClienteViewSchema.
    """
    return {
        "id": cliente.id,
        "cpf": cliente.cpf,
        "nome": cliente.nome,
        "cep": cliente.cep,
        "endereco": cliente.endereco,
        "numero": cliente.numero,
        "complemento": cliente.complemento,
        "bairro": cliente.bairro,
        "cidade": cliente.cidade,
        "uf": cliente.uf,
        "data_criacao" :  cliente.data_criacao,
    }
