'''
Exercício 1: O Verificador de Login (CPF + E-mail)
Objetivo: Solicitar os dados de cadastro de um usuário fictício e, em seguida,
simular uma tentativa de login. O login só será bem-sucedido se o CPF estiver
correto E o e-mail digitado for igual ao e-mail principal OU ao e-mail secundário.

Exercício 2: O Direcionador de Fluxo (M2F Opcional)
Objetivo: Com o usuário já autenticado no passo anterior, verifique se ele possui a
autenticação de dois fatores (M2F) habilitada. Exiba mensagens customizadas
baseadas no estado da configuração.
'''

cpf_cadastrado = 20000000000
email_principal_cadastrado = "usuario@example.com"
email_secundario_cadastrado = "usuario2@example.com"

cpf_tentativa = int(input("Digite o CPF para login: "))
email_principal = input("Digite o e-mail principal: ")
email_secundario = input("Digite o e-mail secundário: ")

if cpf_tentativa == cpf_cadastrado:
    email_tentativa = input("Digite o e-mail para login: ")
    if email_tentativa == email_principal or email_tentativa == email_secundario:
        print("Login bem-sucedido!")
        m2f = input("Você tem autenticação de dois fatores habilitada? (sim/não): ")
        if m2f.lower() == "sim":
            print("M2F habilitado. Acesso concedido com segurança adicional.")
        else:
            print("M2F não habilitado. Acesso concedido, mas recomendamos ativar a autenticação de dois fatores para maior segurança.")
    else:
        print("E-mail incorreto. Login falhou.")
else:
    print("CPF incorreto. Login falhou.")