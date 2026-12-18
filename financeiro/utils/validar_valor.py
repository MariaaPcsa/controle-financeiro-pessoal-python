from decimal import Decimal, InvalidOperation


def validar_valor(valor: Decimal) -> Decimal:
    try:
        valor_decimal = Decimal(str(valor))
    except (InvalidOperation, ValueError):
        raise ValueError("O valor deve ser numérico.") from None

    if not valor_decimal.is_finite() or valor_decimal <= 0:
        raise ValueError("O valor deve ser finito e maior que zero.")
    return valor_decimal
