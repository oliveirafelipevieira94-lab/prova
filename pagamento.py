from abc import ABC, abstractmethod


class Pagamento(ABC):
    def __init__(self, valor_bruto: float):
        if valor_bruto < 0:
            raise ValueError("O valor bruto não pode ser negativo.")
        self.valor_bruto = valor_bruto

    @abstractmethod
    def calcular_valor_final(self) -> float:
        pass

    @property
    def descricao(self) -> str:
        return self.__class__.__name__.replace("Pagamento", "")


class PagamentoDebito(Pagamento):
    def calcular_valor_final(self) -> float:
        return round(self.valor_bruto, 2)


class PagamentoPix(Pagamento):
    DESCONTO = 0.05

    def calcular_valor_final(self) -> float:
        return round(self.valor_bruto * (1 - self.DESCONTO), 2)


class PagamentoDinheiro(Pagamento):
    DESCONTO = 0.03

    def calcular_valor_final(self) -> float:
        return round(self.valor_bruto * (1 - self.DESCONTO), 2)


class PagamentoCartao(Pagamento):
    ACRESCIMO = 0.05

    def calcular_valor_final(self) -> float:
        return round(self.valor_bruto * (1 + self.ACRESCIMO), 2)
