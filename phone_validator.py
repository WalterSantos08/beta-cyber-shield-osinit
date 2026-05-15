def validar_telefone(telefone):
    telefone = ''.join(filter(str.isdigit, telefone))

    if len(telefone) not in [10, 11]:
        return False

    ddd = telefone[:2]

    if ddd == "00":
        return False

    return True