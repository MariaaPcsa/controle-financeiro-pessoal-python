import re
from decimal import Decimal, InvalidOperation

from financeiro.dominio.modelos import TIPOS_VALIDOS


_PADRAO_VALOR = re.compile(r"\d+(?:[,.]\d{1,2})?")
_PADRAO_ID = re.compile(r"[1-9]\d*")


def ler_valor(entrada: str) -> Decimal:
    texto = entrada.strip()
    if not _PADRAO_VALOR.fullmatch(texto):
        raise ValueError("Digite um valor positivo com até duas casas decimais.")

    valor = Decimal(texto.replace(",", "."))
    if valor <= 0:
        raise ValueError("O valor deve ser maior que zero.")
    return valor


def ler_id(entrada: str) -> int:
    texto = entrada.strip()
    if not _PADRAO_ID.fullmatch(texto):
        raise ValueError("Digite um ID inteiro maior que zero.")
    return int(texto)


def validar_tipo(tipo: str) -> str:
    tipo_normalizado = tipo.strip().lower()
    if tipo_normalizado not in TIPOS_VALIDOS:
        raise ValueError("O tipo deve ser 'receita' ou 'despesa'.")
    return tipo_normalizado


def validar_valor(valor: Decimal) -> Decimal:
    try:
        valor_decimal = Decimal(str(valor))
    except (InvalidOperation, ValueError):
        raise ValueError("O valor deve ser numérico.") from None

    if not valor_decimal.is_finite() or valor_decimal <= 0:
        raise ValueError("O valor deve ser finito e maior que zero.")
    return valor_decimal


def validar_texto(texto: str, campo: str) -> str:
    texto_normalizado = texto.strip()
    if not texto_normalizado:
        raise ValueError("O campo {} não pode ficar vazio.".format(campo))
    return texto_normalizado
