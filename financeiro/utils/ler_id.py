import re


_PADRAO_ID = re.compile(r"[1-9]\d*")


def ler_id(entrada: str) -> int:
    texto = entrada.strip()
    if not _PADRAO_ID.fullmatch(texto):
        raise ValueError("Digite um ID inteiro maior que zero.")
    return int(texto)
