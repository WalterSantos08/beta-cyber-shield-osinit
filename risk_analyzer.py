from cpf_validator import validar_cpf
from email_validator import validar_email
from phone_validator import validar_telefone


def analisar_risco(email, telefone, cpf):
    pontuacao = 0

    print("\n===== RELATÓRIO DE RISCO DIGITAL =====")

    if validar_email(email):
        print("E-mail: formato válido.")
        pontuacao += 1
    else:
        print("E-mail: formato inválido.")

    if validar_telefone(telefone):
        print("Telefone: formato válido.")
        pontuacao += 1
    else:
        print("Telefone: formato inválido.")

    if validar_cpf(cpf):
        print("CPF: formato válido.")
        pontuacao += 1
    else:
        print("CPF: formato inválido.")

    print("\n===== RESULTADO =====")

    if pontuacao == 3:
        print("Risco baixo: os dados seguem formatos válidos.")
    elif pontuacao == 2:
        print("Risco médio: existe pelo menos um dado com problema.")
    else:
        print("Risco alto: vários dados parecem inconsistentes.")

    print("Observação: esta análise não consulta bases externas nem identifica terceiros.")