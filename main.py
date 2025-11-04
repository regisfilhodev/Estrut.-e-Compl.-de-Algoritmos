from Tree import *

arvore = Tree()
valores = [30, 20, 40, 10, 25, 35, 50]

for v in valores:
    print(f"\n➡️ Inserindo {v}...")
    arvore.insere(v)
    arvore.exibir()

print("\n✅ Em ordem:")
arvore.em_ordem(arvore.raiz)
print("\n")

# Agora removendo alguns nós
for r in [10, 30, 40]:
    print(f"\n❌ Removendo {r}...")
    arvore.remover(r)
    arvore.exibir()
