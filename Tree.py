class Tree:
    def __init__(self):
        self.raiz = None

    def insere(self, valor):
        if self.raiz is None:
            self.raiz = No(valor)
        else:
            self.raiz = self.raiz.inserir(valor)

    def remover(self, valor):
        if self.raiz is not None:
            self.raiz = self.raiz.remover(valor)

    def em_ordem(self, no):
        if no is not None:
            self.em_ordem(no.esq)
            print(no.info, end=" ")
            self.em_ordem(no.dir)

    # Exibição com ligações entre os nós (centralizado e descendo)
    def exibir(self):
        linhas, *_ = self._exibir_aux(self.raiz)
        for linha in linhas:
            print(linha)

    def _exibir_aux(self, no):
        if no is None:
            return [""], 0, 0, 0

        linha_valor = str(no.info)
        largura_valor = len(linha_valor)

        if no.esq is None and no.dir is None:
            return [linha_valor], largura_valor // 2, largura_valor, 1

        # Só tem filho à esquerda
        if no.dir is None:
            linhas_esq, pos_esq, largura_esq, altura_esq = self._exibir_aux(no.esq)
            primeiro = (pos_esq + 1) * " " + (largura_esq - pos_esq - 1) * "_" + linha_valor
            segundo = pos_esq * " " + "╱" + (largura_esq - pos_esq - 1 + largura_valor) * " "
            shifted = [linha + largura_valor * " " for linha in linhas_esq]
            return [primeiro, segundo] + shifted, largura_esq + largura_valor // 2, largura_esq + largura_valor, altura_esq + 2

        # Só tem filho à direita
        if no.esq is None:
            linhas_dir, pos_dir, largura_dir, altura_dir = self._exibir_aux(no.dir)
            primeiro = linha_valor + pos_dir * "_" + (largura_dir - pos_dir) * " "
            segundo = (largura_valor) * " " + "╲" + (largura_dir - pos_dir - 1) * " "
            shifted = [largura_valor * " " + linha for linha in linhas_dir]
            return [primeiro, segundo] + shifted, largura_valor // 2, largura_valor + largura_dir, altura_dir + 2

        # Tem dois filhos
        linhas_esq, pos_esq, largura_esq, altura_esq = self._exibir_aux(no.esq)
        linhas_dir, pos_dir, largura_dir, altura_dir = self._exibir_aux(no.dir)
        primeiro = (
            (pos_esq + 1) * " " + (largura_esq - pos_esq - 1) * "_"
            + linha_valor +
            pos_dir * "_" + (largura_dir - pos_dir) * " "
        )
        segundo = (
            pos_esq * " " + "╱" +
            (largura_esq - pos_esq - 1 + largura_valor + pos_dir) * " " +
            "╲" + (largura_dir - pos_dir - 1) * " "
        )
        altura = max(altura_esq, altura_dir)
        linhas_esq += [" " * largura_esq] * (altura - altura_esq)
        linhas_dir += [" " * largura_dir] * (altura - altura_dir)
        linhas = [a + largura_valor * " " + b for a, b in zip(linhas_esq, linhas_dir)]
        return [primeiro, segundo] + linhas, largura_esq + largura_valor // 2, largura_esq + largura_valor + largura_dir, altura + 2


class No:
    def __init__(self, valor):
        self.info = valor
        self.esq = None
        self.dir = None
        self.altura = 1

    def altura_no(self, no):
        return 0 if no is None else no.altura

    def atualiza_altura(self):
        self.altura = 1 + max(self.altura_no(self.esq), self.altura_no(self.dir))

    def fator_balanceamento(self):
        return self.altura_no(self.esq) - self.altura_no(self.dir)

    def rotacao_direita(self):
        nova_raiz = self.esq
        self.esq = nova_raiz.dir
        nova_raiz.dir = self
        self.atualiza_altura()
        nova_raiz.atualiza_altura()
        return nova_raiz

    def rotacao_esquerda(self):
        nova_raiz = self.dir
        self.dir = nova_raiz.esq
        nova_raiz.esq = self
        self.atualiza_altura()
        nova_raiz.atualiza_altura()
        return nova_raiz

    def balancear(self):
        self.atualiza_altura()
        fb = self.fator_balanceamento()

        if fb > 1:
            if self.esq and self.esq.fator_balanceamento() < 0:
                self.esq = self.esq.rotacao_esquerda()
            return self.rotacao_direita()
        if fb < -1:
            if self.dir and self.dir.fator_balanceamento() > 0:
                self.dir = self.dir.rotacao_direita()
            return self.rotacao_esquerda()
        return self

    def inserir(self, valor):
        if valor < self.info:
            if self.esq is None:
                self.esq = No(valor)
            else:
                self.esq = self.esq.inserir(valor)
        elif valor > self.info:
            if self.dir is None:
                self.dir = No(valor)
            else:
                self.dir = self.dir.inserir(valor)
        return self.balancear()

    def remover(self, valor):
        if valor < self.info:
            if self.esq:
                self.esq = self.esq.remover(valor)
        elif valor > self.info:
            if self.dir:
                self.dir = self.dir.remover(valor)
        else:
            # caso 1: sem filhos
            if self.esq is None and self.dir is None:
                return None
            # caso 2: um filho
            elif self.esq is None:
                return self.dir
            elif self.dir is None:
                return self.esq
            # caso 3: dois filhos
            else:
                sucessor = self.dir
                while sucessor.esq:
                    sucessor = sucessor.esq
                self.info = sucessor.info
                self.dir = self.dir.remover(sucessor.info)

        return self.balancear()
