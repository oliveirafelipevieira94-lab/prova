from pagamento import (
    PagamentoCartao,
    PagamentoDebito,
    PagamentoDinheiro,
    PagamentoPix,
)
from produto import Produto
from venda import Venda


def executar_simulacao(vendas: list[Venda]) -> None:
    valor_base = 200.00

    venda_pix = Venda(valor_base, PagamentoPix(valor_base))
    venda_pix.finalizar_venda()

    venda_dinheiro = Venda(valor_base, PagamentoDinheiro(valor_base))
    venda_dinheiro.finalizar_venda()

    venda_cartao = Venda(valor_base, PagamentoCartao(valor_base))
    venda_cartao.finalizar_venda()

    venda_debito = Venda(valor_base, PagamentoDebito(valor_base))
    venda_debito.finalizar_venda()

    for venda in (venda_pix, venda_dinheiro, venda_cartao, venda_debito):
        print(venda.resumo())
        vendas.append(venda)


def criar_pagamento(tipo: str, valor_bruto: float):
    opcoes = {
        "1": PagamentoPix,
        "2": PagamentoDinheiro,
        "3": PagamentoCartao,
        "4": PagamentoDebito,
    }
    classe_pagamento = opcoes.get(tipo)
    if classe_pagamento is None:
        return None
    return classe_pagamento(valor_bruto)


def cadastrar_produto(produtos: list[Produto]) -> None:
    try:
        codigo = int(input("\nCódigo do produto: "))
        if any(p.codigo == codigo for p in produtos):
            print("Já existe um produto com esse código.")
            return
        nome = input("Nome do produto: ").strip()
        preco = float(input("Preço unitário (R$): "))
        estoque = int(input("Quantidade em estoque: "))
        if not nome or preco < 0 or estoque < 0:
            print("Dados inválidos. Verifique nome, preço e estoque.")
            return
        produtos.append(Produto(codigo=codigo, nome=nome, preco=preco, estoque=estoque))
        print("Produto cadastrado com sucesso!")
    except ValueError:
        print("Entrada inválida! Digite números válidos para código, preço e estoque.")


def buscar_produto(produtos: list[Produto], codigo: int) -> Produto | None:
    for produto in produtos:
        if produto.codigo == codigo:
            return produto
    return None


def alterar_produto(produtos: list[Produto]) -> None:
    try:
        codigo = int(input("\nCódigo do produto a alterar: "))
        produto = buscar_produto(produtos, codigo)
        if not produto:
            print("Produto não encontrado.")
            return

        novo_nome = input(f"Novo nome [{produto.nome}]: ").strip()
        preco_str = input(f"Novo preço [{produto.preco:.2f}]: ").strip()
        estoque_str = input(f"Novo estoque [{produto.estoque}]: ").strip()

        if novo_nome:
            produto.nome = novo_nome
        if preco_str:
            novo_preco = float(preco_str)
            if novo_preco < 0:
                print("Preço não pode ser negativo.")
                return
            produto.preco = novo_preco
        if estoque_str:
            novo_estoque = int(estoque_str)
            if novo_estoque < 0:
                print("Estoque não pode ser negativo.")
                return
            produto.estoque = novo_estoque

        print("Produto alterado com sucesso!")
    except ValueError:
        print("Entrada inválida! Alteração cancelada.")


def listar_produtos(produtos: list[Produto]) -> None:
    print("\n--- PRODUTOS CADASTRADOS ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
    for p in produtos:
        print(f"[{p.codigo}] {p.nome} | Preço: R$ {p.preco:.2f} | Estoque: {p.estoque}")


def realizar_venda(produtos: list[Produto], vendas: list[Venda]) -> None:
    if not produtos:
        print("\nCadastre ao menos um produto antes de realizar uma venda.")
        return

    listar_produtos(produtos)
    try:
        codigo = int(input("\nDigite o código do produto: "))
        produto = buscar_produto(produtos, codigo)
        if not produto:
            print("Produto não encontrado.")
            return

        quantidade = int(input("Quantidade: "))
        if quantidade <= 0:
            print("A quantidade deve ser maior que zero.")
            return
        if quantidade > produto.estoque:
            print(f"Estoque insuficiente! Disponível: {produto.estoque}")
            return

        print("\nModalidade de pagamento:")
        print("1. Pix (5% de desconto)")
        print("2. Dinheiro (3% de desconto)")
        print("3. Cartao (5% de acréscimo)")
        print("4. Debito (sem alteração)")
        tipo_pag = input("Escolha a modalidade: ").strip()

        valor_bruto = round(produto.preco * quantidade, 2)
        pagamento = criar_pagamento(tipo_pag, valor_bruto)
        if pagamento is None:
            print("Modalidade de pagamento inválida.")
            return

        produto.estoque -= quantidade
        venda = Venda(valor_bruto, pagamento)
        venda.finalizar_venda()
        vendas.append(venda)

        print("\nVenda registrada:")
        print(venda.resumo())
    except ValueError:
        print("Entrada inválida! Venda cancelada.")


def relatorio_vendas(vendas: list[Venda]) -> None:
    print("\n--- RELATÓRIO DE VENDAS ---")
    if not vendas:
        print("Nenhuma venda registrada até o momento.")
        return

    total_bruto = 0.0
    total_final = 0.0

    for idx, venda in enumerate(vendas, start=1):
        print(f"{idx}. {venda.resumo()}")
        total_bruto += venda.valor_bruto
        if venda.valor_final is not None:
            total_final += venda.valor_final

    print("-" * 60)
    print(f"Total de vendas: {len(vendas)} | Bruto: R$ {total_bruto:.2f} | Final: R$ {total_final:.2f}")


def main() -> None:
    produtos: list[Produto] = []
    vendas: list[Venda] = []

    print("--- SIMULAÇÃO INICIAL ---")
    executar_simulacao(vendas)

    while True:
        print("\n==========================================")
        print("             SISTEMA DE VENDAS            ")
        print("==========================================")
        print("1. Cadastrar produto")
        print("2. Alterar produto")
        print("3. Listar produtos")
        print("4. Realizar venda")
        print("5. Relatório de vendas")
        print("0. Sair")
        print("==========================================")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_produto(produtos)
        elif opcao == "2":
            alterar_produto(produtos)
        elif opcao == "3":
            listar_produtos(produtos)
        elif opcao == "4":
            realizar_venda(produtos, vendas)
        elif opcao == "5":
            relatorio_vendas(vendas)
        elif opcao == "0":
            print("\nEncerrando o sistema de vendas...")
            break
        else:
            print("\nOpção inválida! Tente novamente.")

        input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()
  
