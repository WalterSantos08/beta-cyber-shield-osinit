from cpf_validator import validar_cpf
from email_validator import validar_email
from phone_validator import validar_telefone
from risk_analyzer import analisar_risco


def menu():
    print("=" * 50)
    print("        CYBER SHIELD OSINT")
    print("   Ferramenta Ética de Segurança Digital")
    print("=" * 50)
    print("1 - Validar CPF")
    print("2 - Validar E-mail")
    print("3 - Validar Telefone")
    print("4 - Análise de risco")
    print("0 - Sair")
    print("=" * 50)


def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cpf = input("Digite o CPF para validar: ")

            if validar_cpf(cpf):
                print("CPF válido.")
            else:
                print("CPF inválido.")

        elif opcao == "2":
            email = input("Digite o e-mail para validar: ")

            if validar_email(email):
                print("E-mail válido.")
            else:
                print("E-mail inválido.")

        elif opcao == "3":
            telefone = input("Digite o telefone para validar: ")

            if validar_telefone(telefone):
                print("Telefone válido.")
            else:
                print("Telefone inválido.")

        elif opcao == "4":
            email = input("Digite seu e-mail: ")
            telefone = input("Digite seu telefone: ")
            cpf = input("Digite seu CPF: ")

            analisar_risco(email, telefone, cpf)

        elif opcao == "0":
            print("Encerrando o Cyber Shield OSINT...")
            break

        else:
            print("Opção inválida.")

        input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    main()