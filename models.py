import math
from abc import ABC, abstractmethod


class Filme:
    def __init__(
        self,
        id: int,
        titulo: str,
        genero: str,
        duracao_min: int,
        classificacao: str,
    ) -> None:
        if not titulo or not titulo.strip():
            raise ValueError("O título do filme não pode ser vazio.")
        if not genero or not genero.strip():
            raise ValueError("O gênero do filme não pode ser vazio.")
        if duracao_min <= 0:
            raise ValueError("A duração do filme deve ser maior que zero.")
        if not classificacao or not classificacao.strip():
            raise ValueError("A classificação do filme não pode ser vazia.")

        self.id = id
        self.titulo = titulo.strip()
        self.genero = genero.strip()
        self.duracao_min = duracao_min
        self.classificacao = classificacao.strip()

    def exibir_info(self) -> str:
        return (
            f"[{self.id}] {self.titulo} | Gênero: {self.genero} | "
            f"Duração: {self.duracao_min} min | Classificação: {self.classificacao}"
        )


class Sala:
    def __init__(
        self,
        numero: int,
        fileiras: int,
        colunas: int,
    ) -> None:
        if numero <= 0:
            raise ValueError("O número da sala deve ser maior que zero.")
        if fileiras <= 0 or colunas <= 0:
            raise ValueError(
                "Número de fileiras e cadeiras por fileira devem ser maiores que zero."
            )

        self.numero = numero
        self.fileiras = fileiras
        self.colunas = colunas

    def calcular_capacidade(self) -> int:
        return self.fileiras * self.colunas

    def exibir_info(self) -> str:
        return (
            f"Sala {self.numero} | "
            f"Fileiras: {self.fileiras} | Cadeiras/fileira: {self.colunas} | "
            f"Capacidade: {self.calcular_capacidade()} lugares"
        )


class Ingresso(ABC):
    def __init__(self, codigo: str, assento: int, preco_base: float) -> None:
        if not codigo or not codigo.strip():
            raise ValueError("O código do ingresso não pode ser vazio.")
        if not math.isfinite(preco_base) or preco_base < 0:
            raise ValueError("O preço base deve ser um número válido e não negativo.")
        if assento <= 0:
            raise ValueError("O número do assento deve ser maior que zero.")

        self.codigo = codigo.strip()
        self.assento = assento
        self.preco_base = preco_base

    @abstractmethod
    def calcular_valor(self) -> float:
        pass

    @abstractmethod
    def obter_tipo(self) -> str:
        pass

    def exibir_comprovante(self) -> str:
        return (
            f"--- COMPROVANTE DE INGRESSO ---\n"
            f"Código: {self.codigo}\n"
            f"Tipo: {self.obter_tipo()}\n"
            f"Assento: {self.assento}\n"
            f"Valor pago: R$ {self.calcular_valor():.2f}"
        )


class IngressoInteiro(Ingresso):
    def calcular_valor(self) -> float:
        return self.preco_base

    def obter_tipo(self) -> str:
        return "Inteira"


class IngressoMeia(Ingresso):
    def calcular_valor(self) -> float:
        return self.preco_base * 0.5

    def obter_tipo(self) -> str:
        return "Meia-entrada"


class Sessao:
    def __init__(
        self,
        id: int,
        filme: Filme,
        sala: Sala,
        horario: str,
        preco_base: float,
    ) -> None:
        if not horario or not horario.strip():
            raise ValueError("O horário da sessão não pode ser vazio.")
        if not math.isfinite(preco_base) or preco_base < 0:
            raise ValueError("O preço base da sessão deve ser um número válido e não negativo.")

        self.id = id
        self.filme = filme  # Agregação
        self.sala = sala  # Agregação
        self.horario = horario.strip()
        self.preco_base = preco_base
        self.mapa_assentos: list[list[bool]] = self._criar_mapa_vazio()
        self.ingressos_vendidos: list[Ingresso] = []

    def _criar_mapa_vazio(self) -> list[list[bool]]:
        return [
            [False for _ in range(self.sala.colunas)]
            for _ in range(self.sala.fileiras)
        ]

    def _converter_assento(self, assento: int) -> tuple[int, int]:
        capacidade = self.sala.calcular_capacidade()
        if assento < 1 or assento > capacidade:
            raise ValueError(
                f"Assento inválido. Escolha um número entre 1 e {capacidade}."
            )
        linha = (assento - 1) // self.sala.colunas
        coluna = (assento - 1) % self.sala.colunas
        return linha, coluna

    def verificar_assento_livre(self, assento: int) -> bool:
        try:
            linha, coluna = self._converter_assento(assento)
        except ValueError:
            return False
        return not self.mapa_assentos[linha][coluna]

    def reservar_assento(self, assento: int) -> bool:
        linha, coluna = self._converter_assento(assento)
        if self.mapa_assentos[linha][coluna]:
            return False
        self.mapa_assentos[linha][coluna] = True
        return True

    def registrar_ingresso(self, ingresso: Ingresso) -> None:
        self.ingressos_vendidos.append(ingresso)

    def contar_assentos_livres(self) -> int:
        return sum(
            1
            for linha in self.mapa_assentos
            for ocupado in linha
            if not ocupado
        )

    def exibir_mapa_assentos(self) -> str:
        capacidade = self.sala.calcular_capacidade()
        largura = max(2, len(str(capacidade)))
        largura_fileira = max(2, len(str(self.sala.fileiras)))

        linhas_formatadas: list[str] = []
        for idx_linha, linha in enumerate(self.mapa_assentos):
            celulas: list[str] = []
            for idx_coluna, ocupado in enumerate(linha):
                numero_assento = idx_linha * self.sala.colunas + idx_coluna + 1
                simbolo = "X" if ocupado else str(numero_assento)
                celulas.append(f"[{simbolo:>{largura}}]")
            prefixo = f"F{idx_linha + 1:0{largura_fileira}d} | "
            linhas_formatadas.append(f"{prefixo}{' '.join(celulas)}")

        prefixo_len = largura_fileira + 4
        largura_grade = len(linhas_formatadas[0]) - prefixo_len if linhas_formatadas else 20
        largura_tela = max(largura_grade, 12)
        tela = " TELA ".center(largura_tela, "=")

        cabecalho = f"{' ' * prefixo_len}{tela}"
        legenda = (
            f"Legenda: [N] Livre | [X] Ocupado | "
            f"Livres: {self.contar_assentos_livres()}/{capacidade}"
        )

        return "\n".join([cabecalho, "", *linhas_formatadas, "", legenda])

    def calcular_faturamento(self) -> float:
        return sum(ingresso.calcular_valor() for ingresso in self.ingressos_vendidos)

    def exibir_info(self) -> str:
        capacidade = self.sala.calcular_capacidade()
        livres = self.contar_assentos_livres()
        return (
            f"[Sessão {self.id}] {self.filme.titulo} | "
            f"Sala {self.sala.numero} | "
            f"Horário: {self.horario} | "
            f"Preço: R$ {self.preco_base:.2f} | "
            f"Assentos livres: {livres}/{capacidade}"
        )
