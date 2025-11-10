# 🧮 Sistema de Cadastro de Alunos — Python

## 📖 Descrição
Este é um sistema simples de **cadastro e gerenciamento de notas de alunos**, desenvolvido em **Python** como atividade acadêmica.  
O programa permite cadastrar alunos, calcular suas médias, exibir a situação (aprovado, recuperação ou reprovado) e salvar os dados em um arquivo `.txt`.

---

## ⚙️ Funcionalidades
- 🧑‍🎓 **Cadastrar alunos:** informe o nome e três notas.
- 🧾 **Cálculo automático da média:** o sistema soma as notas e divide por 3.
- 📊 **Situação do aluno:**  
  - Média ≥ 7 → ✅ Aprovado  
  - Média ≥ 4 e < 7 → ⚠️ Recuperação  
  - Média < 4 → ❌ Reprovado
- 📂 **Salvar os dados:** todos os cadastros são gravados no arquivo `alunos.txt`.
- 🔍 **Consultar lista de alunos:** exibe nome, média e situação de cada aluno.

---

## 🧠 Lógica Principal

A função `calcular_media()` define a situação de cada aluno conforme a média calculada:

```python
def calcular_media(media):
    if media >= 7:
        return "Aluno(a) aprovado(a)!"
    elif media >= 4:
        return "Aluno(a) em recuperação!"
    else:
        return "Aluno(a) reprovado(a)!"
```

## 💾 Estrutura do Arquivo alunos.txt
```scss
Nome;Nota1;Nota2;Nota3;Média;Situação
Exemplo: João;8.0;7.5;9.0;8.17;Aluno(a) aprovado(a)!
```
## ▶️ Como Executar

1. Certifique-se de ter o Python 3 instalado.
2. Salve o código em um arquivo chamado, por exemplo, sistema_alunos.py.
3. Execute no terminal:
```bash
python sistema_alunos.py
```
4. Escolha uma das opções do menu:
```bash
1 - Cadastrar novo aluno
2 - Consultar lista de alunos
3 - Sair
```

## 🧩 Exemplo de Uso
```css
--- Sistema de Cadastro de Alunos ---
1 - Cadastrar novo aluno
2 - Consultar lista de alunos
3 - Sair
Escolha uma opção: 1

Informe o nome do aluno: Maria
Informe a primeira nota: 6
Informe a segunda nota: 8
Informe a terceira nota: 7
Aluno(a) Maria cadastrado(a) com média 7.00 — Aluno(a) aprovado(a)!

--- Sistema de Cadastro de Alunos ---
1 - Cadastrar novo aluno
2 - Consultar lista de alunos
3 - Sair
```

## ✨ Autora

- 👩‍💻 Andressa de Pinho Barreto
- 📍 Alagoinhas – BA
- 🎓 Estudante de Sistemas de Informação e Técnico em Desenvolvimento de Sistemas (SENAI)
- 🔗 <a href="https://www.linkedin.com/in/andressa-barreto-5755112a6/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
