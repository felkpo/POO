# =========================================================
# 1. HIERARQUIA DE CLASSES E ENCAPSULAMENTO
# =========================================================

class Veiculo:
    """Superclasse que representa um veículo genérico da frota."""

    def __init__(self, modelo, placa, valor_diaria):
        self.__modelo = modelo
        self.__placa = placa
        self.__valor_diaria = self._validar_valor(valor_diaria)

    # ---------------- Getters ----------------
    def get_modelo(self):
        return self.__modelo

    def get_placa(self):
        return self.__placa

    def get_valor_diaria(self):
        return self.__valor_diaria

    # ---------------- Setters (com validação) ----------------
    def set_modelo(self, modelo):
        if not modelo or not str(modelo).strip():
            raise ValueError("O modelo não pode ser vazio.")
        self.__modelo = modelo

    def set_placa(self, placa):
        if not placa or not str(placa).strip():
            raise ValueError("A placa não pode ser vazia.")
        self.__placa = placa

    def set_valor_diaria(self, valor_diaria):
        self.__valor_diaria = self._validar_valor(valor_diaria)

    @staticmethod
    def _validar_valor(valor):
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            raise ValueError("O valor da diária deve ser numérico.")
        if valor <= 0:
            raise ValueError("O valor da diária deve ser maior que zero.")
        return valor

    # ---------------- Polimorfismo ----------------
    def calcular_aluguel(self, dias):
        """Método base. As subclasses devem sobrescrever esta lógica."""
        if dias <= 0:
            raise ValueError("A quantidade de dias deve ser maior que zero.")
        return self.__valor_diaria * dias

    def __str__(self):
        return f"{self.__class__.__name__}: {self.__modelo} | Placa: {self.__placa} | Diária: R$ {self.__valor_diaria:.2f}"


# =========================================================
# SUBCLASSES
# =========================================================

class Carro(Veiculo):
    """Veículo do tipo carro: aluguel + taxa fixa de limpeza."""

    TAXA_LIMPEZA = 50.00

    def __init__(self, modelo, placa, valor_diaria, portas):
        super().__init__(modelo, placa, valor_diaria)
        self.__portas = self._validar_portas(portas)

    def get_portas(self):
        return self.__portas

    def set_portas(self, portas):
        self.__portas = self._validar_portas(portas)

    @staticmethod
    def _validar_portas(portas):
        try:
            portas = int(portas)
        except (TypeError, ValueError):
            raise ValueError("O número de portas deve ser um número inteiro.")
        if portas <= 0:
            raise ValueError("O número de portas deve ser maior que zero.")
        return portas

    def calcular_aluguel(self, dias):
        if dias <= 0:
            raise ValueError("A quantidade de dias deve ser maior que zero.")
        valor_base = self.get_valor_diaria() * dias
        return valor_base + self.TAXA_LIMPEZA

    def __str__(self):
        return f"{super().__str__()} | Portas: {self.__portas}"


class Moto(Veiculo):
    """Veículo do tipo moto: aluguel com 10% de desconto."""

    DESCONTO = 0.10

    def __init__(self, modelo, placa, valor_diaria, cilindradas):
        super().__init__(modelo, placa, valor_diaria)
        self.__cilindradas = self._validar_cilindradas(cilindradas)

    def get_cilindradas(self):
        return self.__cilindradas

    def set_cilindradas(self, cilindradas):
        self.__cilindradas = self._validar_cilindradas(cilindradas)

    @staticmethod
    def _validar_cilindradas(cilindradas):
        try:
            cilindradas = int(cilindradas)
        except (TypeError, ValueError):
            raise ValueError("A cilindrada deve ser um número inteiro.")
        if cilindradas <= 0:
            raise ValueError("A cilindrada deve ser maior que zero.")
        return cilindradas

    def calcular_aluguel(self, dias):
        if dias <= 0:
            raise ValueError("A quantidade de dias deve ser maior que zero.")
        valor_base = self.get_valor_diaria() * dias
        return valor_base * (1 - self.DESCONTO)

    def __str__(self):
        return f"{super().__str__()} | Cilindradas: {self.__cilindradas}"


# =========================================================
# 3. FUNÇÕES AUXILIARES DE ENTRADA (BLINDAGEM)
# =========================================================

def ler_inteiro(mensagem):
    """Lê um número inteiro do usuário, tratando ValueError."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print(">> Entrada inválida! Digite um número inteiro.\n")


def ler_float(mensagem):
    """Lê um número float do usuário, tratando ValueError."""
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print(">> Entrada inválida! Digite um valor numérico (ex: 150.00).\n")


def ler_texto(mensagem):
    """Lê um texto não vazio do usuário."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print(">> Entrada inválida! O campo não pode ficar vazio.\n")


# =========================================================
# FUNÇÕES DO SISTEMA
# =========================================================

def cadastrar_carro(frota):
    print("\n--- Cadastro de Carro ---")
    try:
        modelo = ler_texto("Modelo: ")
        placa = ler_texto("Placa: ")
        valor_diaria = ler_float("Valor da diária: R$ ")
        portas = ler_inteiro("Quantidade de portas: ")

        carro = Carro(modelo, placa, valor_diaria, portas)
    except ValueError as erro:
        print(f">> Erro ao cadastrar carro: {erro}")
    else:
        frota.append(carro)
        print(">> Carro cadastrado com sucesso!")
    finally:
        print("--- Fim do cadastro de carro ---\n")


def cadastrar_moto(frota):
    print("\n--- Cadastro de Moto ---")
    try:
        modelo = ler_texto("Modelo: ")
        placa = ler_texto("Placa: ")
        valor_diaria = ler_float("Valor da diária: R$ ")
        cilindradas = ler_inteiro("Cilindradas: ")

        moto = Moto(modelo, placa, valor_diaria, cilindradas)
    except ValueError as erro:
        print(f">> Erro ao cadastrar moto: {erro}")
    else:
        frota.append(moto)
        print(">> Moto cadastrada com sucesso!")
    finally:
        print("--- Fim do cadastro de moto ---\n")


def listar_frota(frota):
    print("\n--- Frota Cadastrada ---")
    if not frota:
        print("Nenhum veículo cadastrado.")
    else:
        for indice, veiculo in enumerate(frota, start=1):
            print(f"{indice}. {veiculo}")
    print("------------------------\n")


def calcular_alugueis(frota):
    """Processa o valor do aluguel de forma polimórfica para toda a frota."""
    print("\n--- Cálculo de Aluguel da Frota ---")
    if not frota:
        print("Nenhum veículo cadastrado para calcular aluguel.\n")
        return

    try:
        dias = ler_inteiro("Quantidade de dias de locação (para toda a frota): ")
        if dias <= 0:
            raise ValueError("A quantidade de dias deve ser maior que zero.")
    except ValueError as erro:
        print(f">> Erro: {erro}\n")
        return

    total_geral = 0.0
    # Laço polimórfico: cada objeto executa sua própria versão de calcular_aluguel
    for veiculo in frota:
        try:
            valor = veiculo.calcular_aluguel(dias)
        except ValueError as erro:
            print(f">> Não foi possível calcular o aluguel de {veiculo.get_placa()}: {erro}")
        else:
            total_geral += valor
            print(f"{veiculo.get_modelo()} ({veiculo.get_placa()}) -> R$ {valor:.2f}")

    print(f"\nTOTAL GERAL DA FROTA: R$ {total_geral:.2f}")
    print("------------------------------------\n")


def calcular_aluguel_individual(frota):
    """Calcula o aluguel de um único veículo, buscado pela placa."""
    print("\n--- Cálculo de Aluguel Individual ---")
    if not frota:
        print("Nenhum veículo cadastrado.\n")
        return

    placa = ler_texto("Digite a placa do veículo: ")

    try:
        veiculo_encontrado = None
        for veiculo in frota:
            if veiculo.get_placa().lower() == placa.lower():
                veiculo_encontrado = veiculo
                break

        if veiculo_encontrado is None:
            raise LookupError(f"Nenhum veículo encontrado com a placa '{placa}'.")

        dias = ler_inteiro("Quantidade de dias de locação: ")
        valor = veiculo_encontrado.calcular_aluguel(dias)

    except LookupError as erro:
        print(f">> Erro de busca: {erro}")
    except ValueError as erro:
        print(f">> Erro de valor: {erro}")
    else:
        print(f">> Valor do aluguel de {veiculo_encontrado.get_modelo()}: R$ {valor:.2f}")
    finally:
        print("--- Fim da consulta individual ---\n")


# =========================================================
# MENU PRINCIPAL
# =========================================================

def exibir_menu():
    print("=" * 45)
    print(" SISTEMA DE GESTÃO DE FROTA E LOCAÇÃO")
    print("=" * 45)
    print("1. Cadastrar Carro")
    print("2. Cadastrar Moto")
    print("3. Listar Frota")
    print("4. Calcular Aluguel de Toda a Frota")
    print("5. Calcular Aluguel de um Veículo Específico")
    print("6. Sair")
    print("=" * 45)


def main():
    # Lista centralizada que armazena objetos heterogêneos (Carro e Moto)
    frota = []

    while True:
        exibir_menu()
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print(">> Opção inválida! Digite apenas números.\n")
            continue

        try:
            if opcao == 1:
                cadastrar_carro(frota)
            elif opcao == 2:
                cadastrar_moto(frota)
            elif opcao == 3:
                listar_frota(frota)
            elif opcao == 4:
                calcular_alugueis(frota)
            elif opcao == 5:
                calcular_aluguel_individual(frota)
            elif opcao == 6:
                print("\nEncerrando o sistema. Até logo!")
                break
            else:
                raise LookupError("Opção fora do intervalo permitido (1 a 6).")
        except LookupError as erro:
            print(f">> Erro no menu: {erro}\n")
        except Exception as erro:
            # Rede de segurança final: garante que o programa nunca trave.
            print(f">> Ocorreu um erro inesperado: {erro}\n")


if __name__ == "__main__":
    main()
