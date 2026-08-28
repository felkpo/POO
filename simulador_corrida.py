from abc import ABC, abstractmethod


class Veiculo(ABC):
    """Classe abstrata que define a interface comum a todos os veículos."""

    def __init__(self, modelo):
        self.modelo = modelo

    @abstractmethod
    def acelerar(self):
        pass


class Carro(Veiculo):
    def acelerar(self):
        print(f"🚗 {self.modelo} (Carro): acelerando suavemente no asfalto!")


class Moto(Veiculo):
    def acelerar(self):
        print(f"🏍️ {self.modelo} (Moto): empinando e disparando na pista!")


class Caminhao(Veiculo):
    def acelerar(self):
        print(f"🚛 {self.modelo} (Caminhão): acelerando devagar por causa do peso da carga!")


# ---------------------------------------------------------------------------
# Desafio de aprofundamento (bônus): nova classe sem alterar o laço for
# ---------------------------------------------------------------------------
class CarroEletrico(Veiculo):
    def acelerar(self):
        print(f"⚡ {self.modelo} (Carro Elétrico): aceleração instantânea e silenciosa!")


def main():
    # Lista heterogênea contendo objetos de tipos diferentes
    pista_de_corrida = [
        Carro("Fusca"),
        Moto("CB500"),
        Caminhao("Volvo FH"),
        CarroEletrico("Tesla Model 3"),
    ]

    print("=== INÍCIO DA CORRIDA ===\n")

    # Execução polimórfica: o mesmo laço funciona para qualquer subclasse de Veiculo
    for veiculo in pista_de_corrida:
        veiculo.acelerar()

    print("\n=== FIM DA CORRIDA ===")


if __name__ == "__main__":
    main()
