from financeiro.domain.modelos import TIPOS_VALIDOS


def validar_tipo(tipo: str) -> str:
    tipo_normalizado = tipo.strip().lower()
    if tipo_normalizado not in TIPOS_VALIDOS:
        raise ValueError("O tipo deve ser 'receita' ou 'despesa'.")
    return tipo_normalizado
