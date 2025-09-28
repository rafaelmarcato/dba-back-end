from sqlalchemy import Column, String, Integer, DateTime, Text
from datetime import datetime, timezone
from typing import Union

from  model import Base


class Cliente(Base):
    __tablename__ = 'cliente'

    id = Column("pk_cliente", Integer, primary_key=True)
    nome = Column(String(200))
    cpf = Column(String(14), unique=True)
    cep = Column(String(9))
    endereco = Column(String(200))
    numero = Column(String(20))
    complemento = Column(String(100))
    bairro = Column(String(100))
    cidade = Column(String(100))
    uf = Column(String(8))
    data_criacao = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    def __init__(self, nome:str, cpf:str, cep:str, endereco:str, numero:str, complemento:str, 
                 bairro:str, cidade:str, uf:str, data_criacao:Union[DateTime, None] = None):
        """
        Cria um cliente

        Arguments:
            nome: nome do cliente
            cpf: CPF
            cep: CEP
            endereco: Endereço
            numero: Número
            complemento: Complemento
            bairro: Bairro
            cidade: Cidade
            uf: Estado 
            data_criacao: data de quando o cliente foi criado
        """
        self.nome = nome
        self.cpf = cpf
        self.cep = cep
        self.endereco = endereco
        self.numero = numero
        self.complemento = complemento
        self.bairro = bairro
        self.cidade = cidade
        self.uf = uf
        
        # se não for informada, será o data exata da inserção no banco
        if data_criacao:
            self.data_criacao = data_criacao