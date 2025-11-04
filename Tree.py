class Tree:
    def __init__(self):
        self.raiz = None

    def insere(self, valor):
        if self.raiz == None:
            self.raiz = No(valor)
        else:
            self.raiz = self.raiz.inserir(valor)

    def em_ordem(self, no):
        if no != None:
            self.em_ordem(no.esq)
            print(no.info)
            self.em_ordem(no.dir)

    # ===== NOVA FUNÇÃO PARA EXIBIR A ÁRVORE =====
    def exibir(self):
        linhas, *_ = self._exibir_no(self.raiz)
        for linha in linhas:
            print(linha)

    def _exibir_no(self, no):
        """Desenha a árvore com o nó raiz central e galhos para baixo."""
        if no is None:
            return [], 0, 0, 0

        linha_info = str(no.info)
        largura_no = len(linha_info)

        # Nó folha
        if no.esq is None and no.dir is None:
            return [linha_info], largura_no, 1, largura_no // 2

        # Esquerda e direita
        esq_linhas, esq_larg, esq_alt, esq_centro = self._exibir_no(no.esq)
        dir_linhas, dir_larg, dir_alt, dir_centro = self._exibir_no(no.dir)

        # Altura máxima
        altura = max(esq_alt, dir_alt)

        # Espaço entre subárvores
        espacamento = 3
        largura_total = esq_larg + espacamento + dir_larg

        centro = esq_larg + espacamento // 2

        # Primeira linha (valor do nó)
        linha_raiz = (
            " " * (esq_centro + 1)
            + "_" * (esq_larg - esq_centro - 1)
            + linha_info
            + "_" * dir_centro
            + " " * (dir_larg - dir_centro)
        )

        # Segunda linha (ligações)
        linha_ligacoes = (
            " " * esq_centro
            + ("/" if no.esq else " ")
            + " " * (esq_larg - esq_centro - 1 + largura_no + dir_centro)
            + ("\\" if no.dir else " ")
        )

        # Combinar as linhas
        linhas_finais = [linha_raiz, linha_ligacoes]

        # Preencher subárvores
        for i in range(altura):
            e = esq_linhas[i] if i < len(esq_linhas) else " " * esq_larg
            d = dir_linhas[i] if i < len(dir_linhas) else " " * dir_larg
            linhas_finais.append(e + " " * espacamento + d)

        return linhas_finais, largura_total, altura + 2, centro


class No:
    def __init__(self, valor):
        self.info = valor
        self.esq = None
        self.dir = None
        self.altura = 1

    def altura_no(self, no):
        if no == None:
            return 0
        return no.altura

    def atualiza_altura(self):
        h_esq = self.altura_no(self.esq)
        h_dir = self.altura_no(self.dir)
        self.altura = 1 + max(h_esq, h_dir)

    def fator_balanceamento(self):
        h_esq = self.altura_no(self.esq)
        h_dir = self.altura_no(self.dir)
        return h_esq - h_dir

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
            if self.esq != None and self.esq.fator_balanceamento() < 0:
                self.esq = self.esq.rotacao_esquerda()
            return self.rotacao_direita()

        if fb < -1:
            if self.dir != None and self.dir.fator_balanceamento() > 0:
                self.dir = self.dir.rotacao_direita()
            return self.rotacao_esquerda()

        return self

    def inserir(self, valor):
        if valor < self.info:
            if self.esq == None:
                self.esq = No(valor)
            else:
                self.esq = self.esq.inserir(valor)
        elif valor > self.info:
            if self.dir == None:
                self.dir = No(valor)
            else:
                self.dir = self.dir.inserir(valor)
        return self.balancear()
