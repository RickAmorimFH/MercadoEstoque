# ============================================================
# PROJETO: SISTEMA DE CONTROLE DE ESTOQUE PARA MERCADO
# Disciplina: Orientação a Objetos com Python
# Equipe:
# - Fernando Henrique de Amorim
# - Ryhan Camilo Campos
# - Dylan Henrique de Almeida Sousa
# ============================================================

class Produto:
    def __init__(self, codigo, nome, categoria, preco, quantidade, estoque_minimo):
        self.codigo = codigo
        self.nome = nome
        self.categoria = categoria
        self.preco = preco
        self.quantidade = quantidade
        self.estoque_minimo = estoque_minimo

    def entrada(self, quantidade):
        if quantidade > 0:
            self.quantidade += quantidade
            print(f"\nEntrada registrada com sucesso! Novo estoque de {self.nome}: {self.quantidade}")
        else:
            print("\nQuantidade inválida. A entrada precisa ser maior que zero.")

    def saida(self, quantidade):
        if quantidade <= 0:
            print("\nQuantidade inválida. A saída precisa ser maior que zero.")
        elif quantidade > self.quantidade:
            print("\nNão é possível realizar a saída. Quantidade maior que o estoque disponível.")
        else:
            self.quantidade -= quantidade
            print(f"\nSaída registrada com sucesso! Novo estoque de {self.nome}: {self.quantidade}")

    def esta_com_estoque_baixo(self):
        return self.quantidade <= self.estoque_minimo

    def valor_total_em_estoque(self):
        return self.preco * self.quantidade

    def exibir_dados(self):
        situacao = "ESTOQUE BAIXO" if self.esta_com_estoque_baixo() else "NORMAL"
        print("-" * 60)
        print(f"Código: {self.codigo}")
        print(f"Produto: {self.nome}")
        print(f"Categoria: {self.categoria}")
        print(f"Preço: R$ {self.preco:.2f}")
        print(f"Quantidade: {self.quantidade}")
        print(f"Estoque mínimo: {self.estoque_minimo}")
        print(f"Valor total em estoque: R$ {self.valor_total_em_estoque():.2f}")
        print(f"Situação: {situacao}")

    def __str__(self):
        return f"{self.codigo} - {self.nome} ({self.quantidade} unidades)"


class Estoque:
    def __init__(self):
        self.produtos = []

    def cadastrar_produto(self, produto):
        if self.buscar_produto_por_codigo(produto.codigo) is not None:
            print("\nJá existe um produto cadastrado com esse código.")
        else:
            self.produtos.append(produto)
            print("\nProduto cadastrado com sucesso!")

    def listar_produtos(self):
        if len(self.produtos) == 0:
            print("\nNenhum produto cadastrado.")
        else:
            print("\nLISTA DE PRODUTOS CADASTRADOS")
            for produto in self.produtos:
                produto.exibir_dados()

    def buscar_produto_por_codigo(self, codigo):
        for produto in self.produtos:
            if produto.codigo == codigo:
                return produto
        return None

    def buscar_produto_por_nome(self, nome):
        encontrados = []
        for produto in self.produtos:
            if nome.lower() in produto.nome.lower():
                encontrados.append(produto)
        return encontrados

    def registrar_entrada(self, codigo, quantidade):
        produto = self.buscar_produto_por_codigo(codigo)
        if produto is None:
            print("\nProduto não encontrado.")
        else:
            produto.entrada(quantidade)

    def registrar_saida(self, codigo, quantidade):
        produto = self.buscar_produto_por_codigo(codigo)
        if produto is None:
            print("\nProduto não encontrado.")
        else:
            produto.saida(quantidade)

    def listar_estoque_baixo(self):
        produtos_baixos = []

        for produto in self.produtos:
            if produto.esta_com_estoque_baixo():
                produtos_baixos.append(produto)

        if len(produtos_baixos) == 0:
            print("\nNenhum produto com estoque baixo.")
        else:
            print("\nPRODUTOS COM ESTOQUE BAIXO")
            for produto in produtos_baixos:
                produto.exibir_dados()

    def relatorio_geral(self):
        if len(self.produtos) == 0:
            print("\nNenhum produto cadastrado para gerar relatório.")
        else:
            total_itens = 0
            valor_total = 0

            for produto in self.produtos:
                total_itens += produto.quantidade
                valor_total += produto.valor_total_em_estoque()

            print("\nRELATÓRIO GERAL DO ESTOQUE")
            print("-" * 60)
            print(f"Quantidade de produtos cadastrados: {len(self.produtos)}")
            print(f"Quantidade total de itens em estoque: {total_itens}")
            print(f"Valor total aproximado em estoque: R$ {valor_total:.2f}")

    def remover_produto(self, codigo):
        produto = self.buscar_produto_por_codigo(codigo)

        if produto is None:
            print("\nProduto não encontrado.")
        else:
            self.produtos.remove(produto)
            print("\nProduto removido com sucesso!")


def mostrar_sobre_projeto():
    print("\nSOBRE O PROJETO")
    print("-" * 60)
    print("Este projeto é um Sistema de Controle de Estoque para Mercado.")
    print("Ele foi desenvolvido em Python, utilizando princípios de Programação")
    print("Orientada a Objetos, como classes, objetos, atributos e métodos.")
    print()
    print("A escolha do tema foi baseada na vivência dos integrantes do grupo.")
    print("Fernando Henrique de Amorim já trabalhou em mercado.")
    print("Dylan Henrique de Almeida Sousa e Ryhan Camilo Campos trabalham")
    print("atualmente em mercado.")
    print()
    print("Com essas experiências, a equipe percebeu que controlar produtos,")
    print("entrada, saída e estoque baixo faz parte do dia a dia de um mercado.")
    print("Por isso, chegamos à conclusão de criar um sistema simples, funcional")
    print("e baseado em situações reais vividas pela equipe.")
    print()
    print("Equipe:")
    print("- Fernando Henrique de Amorim")
    print("- Ryhan Camilo Campos")
    print("- Dylan Henrique de Almeida Sousa")


def carregar_produtos_de_teste(estoque):
    produto1 = Produto(1, "Arroz 5kg", "Alimentos", 28.90, 15, 5)
    produto2 = Produto(2, "Feijão 1kg", "Alimentos", 8.50, 8, 5)
    produto3 = Produto(3, "Óleo de soja", "Alimentos", 7.99, 4, 5)
    produto4 = Produto(4, "Detergente", "Limpeza", 2.49, 20, 10)
    produto5 = Produto(5, "Sabonete", "Higiene", 3.25, 6, 8)

    estoque.cadastrar_produto(produto1)
    estoque.cadastrar_produto(produto2)
    estoque.cadastrar_produto(produto3)
    estoque.cadastrar_produto(produto4)
    estoque.cadastrar_produto(produto5)


def ler_inteiro(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            return valor
        except ValueError:
            print("Digite apenas números inteiros.")


def ler_float(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            return valor
        except ValueError:
            print("Digite um valor válido. Exemplo: 10.50")


def cadastrar_novo_produto(estoque):
    print("\nCADASTRAR NOVO PRODUTO")
    codigo = ler_inteiro("Código do produto: ")

    if estoque.buscar_produto_por_codigo(codigo) is not None:
        print("\nJá existe um produto com esse código.")
        return

    nome = input("Nome do produto: ")
    categoria = input("Categoria: ")
    preco = ler_float("Preço do produto: R$ ")
    quantidade = ler_inteiro("Quantidade inicial: ")
    estoque_minimo = ler_inteiro("Estoque mínimo: ")

    produto = Produto(codigo, nome, categoria, preco, quantidade, estoque_minimo)
    estoque.cadastrar_produto(produto)


def buscar_produto(estoque):
    print("\nBUSCAR PRODUTO")
    nome = input("Digite o nome ou parte do nome do produto: ")

    encontrados = estoque.buscar_produto_por_nome(nome)

    if len(encontrados) == 0:
        print("\nNenhum produto encontrado.")
    else:
        print("\nPRODUTOS ENCONTRADOS")
        for produto in encontrados:
            produto.exibir_dados()


def menu():
    estoque = Estoque()
    carregar_produtos_de_teste(estoque)

    while True:
        print("\n" + "=" * 60)
        print("SISTEMA DE CONTROLE DE ESTOQUE - MERCADO")
        print("=" * 60)
        print("1 - Sobre o projeto")
        print("2 - Cadastrar produto")
        print("3 - Listar produtos")
        print("4 - Buscar produto")
        print("5 - Registrar entrada de mercadoria")
        print("6 - Registrar saída de mercadoria")
        print("7 - Ver produtos com estoque baixo")
        print("8 - Relatório geral")
        print("9 - Remover produto")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            mostrar_sobre_projeto()

        elif opcao == "2":
            cadastrar_novo_produto(estoque)

        elif opcao == "3":
            estoque.listar_produtos()

        elif opcao == "4":
            buscar_produto(estoque)

        elif opcao == "5":
            print("\nREGISTRAR ENTRADA")
            codigo = ler_inteiro("Digite o código do produto: ")
            quantidade = ler_inteiro("Quantidade de entrada: ")
            estoque.registrar_entrada(codigo, quantidade)

        elif opcao == "6":
            print("\nREGISTRAR SAÍDA")
            codigo = ler_inteiro("Digite o código do produto: ")
            quantidade = ler_inteiro("Quantidade de saída: ")
            estoque.registrar_saida(codigo, quantidade)

        elif opcao == "7":
            estoque.listar_estoque_baixo()

        elif opcao == "8":
            estoque.relatorio_geral()

        elif opcao == "9":
            print("\nREMOVER PRODUTO")
            codigo = ler_inteiro("Digite o código do produto: ")
            estoque.remover_produto(codigo)

        elif opcao == "0":
            print("\nSistema encerrado. Obrigado por utilizar!")
            break

        else:
            print("\nOpção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
    menu()
