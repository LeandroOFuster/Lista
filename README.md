# 📋 Listas em Python — Guia Completo

> Um guia prático e visual sobre tudo que você pode fazer com listas em Python!

---

## 📌 Sumário

- [O que é uma Lista?](#-o-que-é-uma-lista)
- [Criando Listas](#-criando-listas)
- [Laço FOR](#-laço-for)
- [append()](#-append---adicionar-elementos)
- [remove()](#-remove---remover-por-valor)
- [pop()](#-pop---remover-por-índice)
- [Matrizes (Listas de Listas)](#-matrizes-listas-de-listas)

---

## 🧠 O que é uma Lista?

Uma **lista** é uma estrutura de dados que armazena múltiplos itens em uma única variável. Em Python, listas são **ordenadas**, **mutáveis** e permitem **valores duplicados**.

```python
frutas = ["🍎 maçã", "🍌 banana", "🍇 uva"]
```

---

## 🛠️ Criando Listas

```python
# Lista vazia
lista_vazia = []

# Lista de números
numeros = [1, 2, 3, 4, 5]

# Lista de strings
nomes = ["Ana", "Bruno", "Carlos"]

# Lista mista
misturada = [42, "Python", True, 3.14, "🐍"]

# Lista com list()
cores = list(("vermelho", "verde", "azul"))

print(misturada)
# Saída: [42, 'Python', True, 3.14, '🐍']
```

---

## 🔁 Laço FOR

O `for` percorre cada elemento da lista, um por vez.

### ✅ Iterando sobre uma lista simples

```python
animais = ["🐶 cachorro", "🐱 gato", "🐦 pássaro"]

for animal in animais:
    print(animal)

# Saída:
# 🐶 cachorro
# 🐱 gato
# 🐦 pássaro
```

### ✅ Iterando com índice usando `enumerate()`

```python
frutas = ["🍎 maçã", "🍊 laranja", "🍋 limão"]

for indice, fruta in enumerate(frutas):
    print(f"Posição {indice}: {fruta}")

# Saída:
# Posição 0: 🍎 maçã
# Posição 1: 🍊 laranja
# Posição 2: 🍋 limão
```

### ✅ Iterando com `range()`

```python
numeros = [10, 20, 30, 40, 50]

for i in range(len(numeros)):
    print(f"numeros[{i}] = {numeros[i]}")

# Saída:
# numeros[0] = 10
# numeros[1] = 20
# ...
```

### ✅ List Comprehension (FOR em uma linha)

```python
quadrados = [x ** 2 for x in range(1, 6)]
print(quadrados)
# Saída: [1, 4, 9, 16, 25]

# Com condição
pares = [x for x in range(10) if x % 2 == 0]
print(pares)
# Saída: [0, 2, 4, 6, 8]
```

### ✅ FOR com duas listas usando `zip()`

```python
nomes = ["🧑 Alice", "👦 Bob", "👩 Carol"]
notas = [9.5, 7.0, 8.8]

for nome, nota in zip(nomes, notas):
    print(f"{nome} → Nota: {nota}")

# Saída:
# 🧑 Alice → Nota: 9.5
# 👦 Bob   → Nota: 7.0
# 👩 Carol → Nota: 8.8
```

---

## ➕ append() — Adicionar Elementos

O `append()` adiciona **um elemento ao final** da lista.

```python
compras = ["🥛 leite", "🍞 pão"]

compras.append("🥚 ovos")
compras.append("🧀 queijo")

print(compras)
# Saída: ['🥛 leite', '🍞 pão', '🥚 ovos', '🧀 queijo']
```

### ✅ Construindo lista dinamicamente com FOR + append()

```python
numeros_pares = []

for numero in range(10):
    if numero % 2 == 0:
        numeros_pares.append(numero)

print(numeros_pares)
# Saída: [0, 2, 4, 6, 8]
```

### ✅ Adicionando entrada do usuário

```python
lista_tarefas = []

for i in range(3):
    tarefa = input(f"Digite a tarefa {i+1}: ")
    lista_tarefas.append(tarefa)

print("📝 Suas tarefas:", lista_tarefas)
```

---

## ❌ remove() — Remover por Valor

O `remove()` remove a **primeira ocorrência** do valor especificado.

```python
frutas = ["🍎 maçã", "🍌 banana", "🍎 maçã", "🍇 uva"]

frutas.remove("🍎 maçã")  # Remove apenas a primeira!

print(frutas)
# Saída: ['🍌 banana', '🍎 maçã', '🍇 uva']
```

### ✅ Removendo com verificação (evita erro)

```python
lista = ["🐶", "🐱", "🐭"]

item = "🐱"

if item in lista:
    lista.remove(item)
    print(f"{item} removido com sucesso!")
else:
    print(f"{item} não encontrado na lista.")

# Saída: 🐱 removido com sucesso!
```

### ✅ Removendo múltiplos itens com FOR

```python
numeros = [1, 2, 3, 2, 4, 2, 5]
remover = 2

while remover in numeros:
    numeros.remove(remover)

print(numeros)
# Saída: [1, 3, 4, 5]
```

> ⚠️ **Atenção:** Nunca use `for` direto para remover itens — use `while` ou itere sobre uma cópia da lista!

---

## 🎯 pop() — Remover por Índice

O `pop()` remove e **retorna** o elemento de uma posição específica. Sem argumento, remove o **último elemento**.

```python
linguagens = ["🐍 Python", "☕ Java", "🦀 Rust", "💎 Ruby"]

ultimo = linguagens.pop()        # Remove o último
print(ultimo)                    # 💎 Ruby

primeiro = linguagens.pop(0)     # Remove o primeiro
print(primeiro)                  # 🐍 Python

print(linguagens)
# Saída: ['☕ Java', '🦀 Rust']
```

### ✅ Diferença entre remove() e pop()

| Método     | Remove por | Retorna o valor? |
|------------|------------|------------------|
| `remove()` | ✅ Valor    | ❌ Não            |
| `pop()`    | ✅ Índice   | ✅ Sim            |

### ✅ Usando pop() para processar uma fila

```python
fila = ["🧑 Cliente 1", "👩 Cliente 2", "👦 Cliente 3"]

while fila:
    atendido = fila.pop(0)  # Remove o primeiro (frente da fila)
    print(f"Atendendo: {atendido}")

# Saída:
# Atendendo: 🧑 Cliente 1
# Atendendo: 👩 Cliente 2
# Atendendo: 👦 Cliente 3
```

### ✅ Usando pop() como pilha (stack)

```python
pilha = []
pilha.append("📄 Documento 1")
pilha.append("📄 Documento 2")
pilha.append("📄 Documento 3")

print(pilha.pop())  # 📄 Documento 3 (último que entrou, primeiro que sai)
print(pilha.pop())  # 📄 Documento 2
```

---

## 🔲 Matrizes (Listas de Listas)

Uma **matriz** é uma lista que contém outras listas — ideal para representar tabelas, grades e dados bidimensionais.

### ✅ Criando uma matriz 3x3

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matriz[0])     # [1, 2, 3]  → primeira linha
print(matriz[1][2])  # 6          → linha 1, coluna 2
```

### ✅ Percorrendo uma matriz com FOR

```python
tabuleiro = [
    ["⬜", "⬛", "⬜"],
    ["⬛", "⬜", "⬛"],
    ["⬜", "⬛", "⬜"]
]

for linha in tabuleiro:
    for celula in linha:
        print(celula, end=" ")
    print()  # quebra de linha

# Saída:
# ⬜ ⬛ ⬜
# ⬛ ⬜ ⬛
# ⬜ ⬛ ⬜
```

### ✅ Criando matriz dinamicamente

```python
linhas = 3
colunas = 3

matriz = []

for i in range(linhas):
    linha = []
    for j in range(colunas):
        linha.append(i * colunas + j + 1)
    matriz.append(linha)

print(matriz)
# Saída: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
```

### ✅ Matriz com List Comprehension

```python
# Matriz 4x4 preenchida com zeros
matriz = [[0 for _ in range(4)] for _ in range(4)]

print(matriz)
# Saída: [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
```

### ✅ Exemplo prático — Notas de alunos

```python
turma = [
    ["🧑 Alice",  9.0, 8.5, 10.0],
    ["👦 Bruno",  6.5, 7.0,  8.0],
    ["👩 Carol",  8.0, 9.5,  7.5],
]

for aluno in turma:
    nome = aluno[0]
    notas = aluno[1:]
    media = sum(notas) / len(notas)
    print(f"{nome} → Média: {media:.1f}")

# Saída:
# 🧑 Alice → Média: 9.2
# 👦 Bruno → Média: 7.2
# 👩 Carol → Média: 8.3
```

---

## 📊 Resumo Rápido

| Operação         | Método/Sintaxe           | Descrição                          |
|------------------|--------------------------|------------------------------------|
| Iterar           | `for x in lista`         | Percorre cada elemento             |
| Iterar c/ índice | `enumerate(lista)`       | Retorna índice + valor             |
| Adicionar        | `lista.append(valor)`    | Adiciona ao final                  |
| Remover (valor)  | `lista.remove(valor)`    | Remove primeira ocorrência         |
| Remover (índice) | `lista.pop(indice)`      | Remove e retorna pelo índice       |
| Matriz           | `lista[linha][coluna]`   | Acessa elemento de matriz 2D       |

---

## 🐍 Tecnologias

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completo-green?style=for-the-badge)

---

> Feito com 💚 para ajudar iniciantes a dominar listas em Python!
