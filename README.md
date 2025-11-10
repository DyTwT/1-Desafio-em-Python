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
