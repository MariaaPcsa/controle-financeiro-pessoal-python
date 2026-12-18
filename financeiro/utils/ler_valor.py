import re
from decimal import Decimal


_PADRAO_VALOR = re.compile(r"\d+(?:[,.]\d{1,2})?")


def ler_valor(entrada: str) -> Decimal:
    texto = entrada.strip()
    if not _PADRAO_VALOR.fullmatch(texto):
        raise ValueError("Digite um valor positivo com até duas casas decimais.")

    valor = Decimal(texto.replace(",", "."))
    if valor <= 0:
        raise ValueError("O valor deve ser maior que zero.")
    return valor
