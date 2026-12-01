from pagamento import Pagamento


class Venda:
    def __init__(self, valor_bruto: float, pagamento: Pagamento):
        if valor_bruto < 0:
            raise ValueError("O valor bruto não pode ser negativo.")
        self.valor_bruto = valor_bruto
        self.pagamento = pagamento
        self.valor_final: float | None = None
        self.finalizada: bool = False

    def finalizar_venda(self) -> float:
        self.pagamento.valor_bruto = self.valor_bruto
        self.valor_final = self.pagamento.calcular_valor_final()
        self.finalizada = True
        return self.valor_final

    def resumo(self) -> str:
        status = "Finalizada" if self.finalizada else "Pendente"
        final_str = (
            f"R$ {self.valor_final:.2f}"
            if self.valor_final is not None
            else "Não calculado"
        )
        return (
            f"Status: {status} | Modalidade: {self.pagamento.descricao} | "
            f"Bruto: R$ {self.valor_bruto:.2f} | Final: {final_str}"
        )
