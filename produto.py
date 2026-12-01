from dataclasses import dataclass


@dataclass
class Produto:
    codigo: int
    nome: str
    preco: float
    estoque: int
