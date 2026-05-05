# projeto_estruturas_lineares

Atividade de miniprojetos em Python — Programação de Computadores · 1º Semestre 2026  
Prof. Marco Antonio Sanches

---

## Desafio 01 — Sistema de Votação de Representantes

**Problema que resolve:**  
Registra votos para os candidatos Ana, Bruno e Carlos, conta os votos ao final e determina o vencedor ou informa empate.

**Estruturas utilizadas:**  
Lista (`list`) para armazenar os votos, método `count()` para contar, condicionais `if/elif/else` para determinar o resultado.

**Como executar:**  
```
python desafio_01_votacao.py
```

**Exemplo de entrada e saída:**  
```
Digite o nome do candidato (fim para encerrar): Ana
Voto registrado para: Ana
Digite o nome do candidato (fim para encerrar): Bruno
Voto registrado para: Bruno
Digite o nome do candidato (fim para encerrar): Ana
Voto registrado para: Ana
Digite o nome do candidato (fim para encerrar): fim

=== RESULTADO DA VOTAÇÃO ===
Ana: 2 votos
Bruno: 1 votos
Carlos: 0 votos
O vencedor é: Ana
```

---

## Desafio 02 — Editor de Texto com Desfazer (Pilha)

**Problema que resolve:**  
Simula um editor de texto onde o usuário digita palavras e pode desfazer a última palavra adicionada, usando o comportamento LIFO de uma pilha.

**Estruturas utilizadas:**  
Pilha implementada com lista (`list`), usando `append()` para adicionar e `pop()` para remover a última palavra.

**Como executar:**  
```
python desafio_02_editor_pilha.py
```

**Exemplo de entrada e saída:**  
```
[1] - Digitar palavra
Escolha uma opção: 1
Digite uma palavra: minha
Palavra adicionada: minha

Escolha uma opção: 1
Digite uma palavra: terra
Palavra adicionada: terra

Escolha uma opção: 2
Palavra removida: terra

Escolha uma opção: 3
Texto atual: minha
```

---

## Desafio 03 — Fila de Atendimento Universitário

**Problema que resolve:**  
Simula a fila de atendimento de uma secretaria acadêmica, onde o primeiro aluno a entrar é o primeiro a ser atendido, seguindo o comportamento FIFO.

**Estruturas utilizadas:**  
Fila implementada com lista (`list`), usando `append()` para o aluno entrar no final e `pop(0)` para chamar o primeiro da fila.

**Como executar:**  
```
python desafio_03_fila_atendimento.py
```

**Exemplo de entrada e saída:**  
```
Escolha uma opção: 1
Nome do aluno: Marco
Marco entrou na fila de atendimento.

Escolha uma opção: 3
Fila atual:
1º - Marco

Escolha uma opção: 2
Chamando aluno: Marco

Escolha uma opção: 3
A fila está vazia.
```
