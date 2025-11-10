def calcular_media(media):
    if media >= 7:
        return "Aluno(a) aprovado(a)!"
    elif media >= 4:
        return "Aluno(a) em recuperação!"
    else:
        return "Aluno(a) reprovado(a)!"

alunos = []

print("\n--- Sistema de Cadastro de Alunos ---")
print("1 - Cadastrar novo aluno")
print("2 - Consultar lista de alunos")
print("3 - Sair")
opcao = input("Escolha uma opção: ")

while opcao != "3":
    if opcao == "1":
        nome = input("Informe o nome do aluno: ")
        n1 = float(input("Informe a primeira nota: "))
        n2 = float(input("Informe a segunda nota: "))
        n3 = float(input("Informe a terceira nota: "))

        media = (n1 + n2 + n3) / 3
        situacao = calcular_media(media)

        aluno = {
            "nome": nome,
            "n1": n1,
            "n2": n2,
            "n3": n3,
            "media": media,
            "situacao": situacao
        }

        alunos.append(aluno)
        print(f"\nAluno(a) {nome} cadastrado(a) com média {media:.2f} — {situacao}.")

        with open("alunos.txt", "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{nome};{n1};{n2};{n3};{media:.2f};{situacao}\n")

    elif opcao == "2":
        print("\n--- Lista de Alunos Cadastrados ---")
        if not alunos:
            print("Nenhum aluno cadastrado ainda.")
        else:
            for a in alunos:
                print(f"{a['nome']} - Média: {a['media']:.2f} - Situação: {a['situacao']}")  
    else:
        print("Opção inválida! Tente novamente!")
                
    print("\n--- Sistema de Cadastro de Alunos ---")
    print("1 - Cadastrar novo aluno")
    print("2 - Consultar lista de alunos")
    print("3 - Sair")
    opcao = input("Escolha uma opção: ")
                
if opcao == "3":
        print("Saindo... Dados salvos em 'alunos.txt'.")