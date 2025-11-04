from Tree import *

arvore = Tree()
#valores = [30, 20, 40, 10, 25, 35, 50]
valores = [ 10,20,25,30,35,40,50]
for v in valores:
    print(f"\nInserindo {v}...")
    arvore.insere(v)
    print("Árvore atual:")
    arvore.exibir()
