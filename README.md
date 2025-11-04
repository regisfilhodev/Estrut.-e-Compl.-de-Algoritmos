# Visualizador de Árvore AVL (Console)

Este projeto implementa uma **árvore AVL** em Python com inserção, balanceamento automático (rotações) e uma **visualização em texto** (console) que exibe a árvore com a raiz central e ramos para a esquerda e para a direita descendo para baixo.

---

## Estrutura do projeto

- `Tree.py` — implementação principal da árvore AVL (classes `Tree` e `No`) e função de exibição (`exibir`).
- `teste.py` — script de teste que insere valores e imprime a árvore passo a passo.

---

## Objetivo

Fornecer:

1. Uma implementação funcional de uma árvore AVL (inserção, atualização de altura, cálculo do fator de balanceamento, rotações esquerda/direita e balanceamento).
2. Uma visualização em ASCII no console com a raiz centralizada e galhos descendentes para esquerda/direita, facilitando a compreensão da estrutura da árvore e das rotações.

---

## Como rodar

1. Certifique-se de que você está usando **Python 3.8+**.
2. Coloque `Tree.py` e `teste.py` na mesma pasta.
3. No terminal, execute:

```bash
python main.py
```
--- 
## Saida Esperada
```bash
#Inserções
➡️ Inserindo 30...
30

➡️ Inserindo 20...
  30
 ╱  
20  

➡️ Inserindo 40...
  30_ 
 ╱   ╲
20  40

➡️ Inserindo 10...
    30_ 
   ╱   ╲
  20  40
 ╱      
10      

... (etc.)

```
---
```bash
#Remoções
❌ Removendo 10...
  __30___
 ╱       ╲
20_     40_
  ╲   ╱   ╲
  25  35  50

❌ Removendo 30...
  __35_
 ╱     ╲
20_   40_
  ╲    ╲
  25    50

❌ Removendo 40...
  __35_
 ╱     ╲
20_   50
  ╲
  25