def validar_texto(texto: str, campo: str) -> str:
    texto_normalizado = texto.strip()
    if not texto_normalizado:
        raise ValueError("O campo {} não pode ficar vazio.".format(campo))
    return texto_normalizado
