from dataclasses import dataclass
from decimal import Decimal


TIPOS_VALIDOS = {"receita", "despesa"}
CATEGORIAS_SUGERIDAS = ("Despesa:","água", "luz", "telefone", "moradia", "alimentação","\nReceitas:","Salário","Bônus","Descimo")


@dataclass(frozen=True)
class Usuario:
    nome: str


@dataclass(frozen=True)
class Transacao:
    id: int
    tipo: str
    valor: Decimal
    descricao: str
    categoria: str
