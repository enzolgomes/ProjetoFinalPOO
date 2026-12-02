import math

from models import Filme, Ingresso, IngressoInteiro, IngressoMeia, Sala, Sessao


class Cinema:
    def __init__(self, nome: str = "CinePOO") -> None:
        self.nome = nome
        self.catalogo_filmes: list[Filme] = []
        self.salas: list[Sala] = []
        self.sessoes: list[Sessao] = []
        self._proximo_id_filme = 1
        self._proximo_id_sessao = 1
        self._proximo_id_ingresso = 1

    #Filmes
    def cadastrar_filme(
        self,
        titulo: str,
        genero: str,
        duracao_min: int,
        classificacao: str,
    ) -> Filme:
        filme = Filme(
            id=self._proximo_id_filme,
            titulo=titulo,
            genero=genero,
            duracao_min=duracao_min,
            classificacao=classificacao,
        )
        self.catalogo_filmes.append(filme)
        self._proximo_id_filme += 1
        return filme

    def listar_filmes(self) -> list[Filme]:
        return list(self.catalogo_filmes)

    def buscar_filme(self, filme_id: int) -> Filme | None:
        for filme in self.catalogo_filmes:
            if filme.id == filme_id:
                return filme
        return None

    #Salas
    def cadastrar_sala(
        self,
        numero: int,
        fileiras: int,
        colunas: int,
    ) -> Sala:
        if self.buscar_sala(numero) is not None:
            raise ValueError(f"Já existe uma sala cadastrada com o número {numero}.")
        sala = Sala(numero=numero, fileiras=fileiras, colunas=colunas)
        self.salas.append(sala)
        return sala

    def listar_salas(self) -> list[Sala]:
        return list(self.salas)

    def buscar_sala(self, numero: int) -> Sala | None:
        for sala in self.salas:
            if sala.numero == numero:
                return sala
        return None

    #Sessões
    def criar_sessao(
        self,
        filme_id: int,
        sala_numero: int,
        horario: str,
        preco_base: float,
    ) -> Sessao:
        filme = self.buscar_filme(filme_id)
        if filme is None:
            raise ValueError(f"Filme com ID {filme_id} não encontrado.")

        sala = self.buscar_sala(sala_numero)
        if sala is None:
            raise ValueError(f"Sala {sala_numero} não encontrada.")

        sessao = Sessao(
            id=self._proximo_id_sessao,
            filme=filme,
            sala=sala,
            horario=horario,
            preco_base=preco_base,
        )
        self.sessoes.append(sessao)
        self._proximo_id_sessao += 1
        return sessao

    def consultar_sessoes(self) -> list[Sessao]:
        return list(self.sessoes)

    def buscar_sessao(self, sessao_id: int) -> Sessao | None:
        for sessao in self.sessoes:
            if sessao.id == sessao_id:
                return sessao
        return None

    def editar_sessao(
        self,
        sessao_id: int,
        filme_id: int | None = None,
        sala_numero: int | None = None,
        horario: str | None = None,
        preco_base: float | None = None,
    ) -> Sessao:
        sessao = self.buscar_sessao(sessao_id)
        if sessao is None:
            raise ValueError(f"Sessão com ID {sessao_id} não encontrada.")

        novo_filme = sessao.filme
        if filme_id is not None:
            filme_encontrado = self.buscar_filme(filme_id)
            if filme_encontrado is None:
                raise ValueError(f"Filme com ID {filme_id} não encontrado.")
            novo_filme = filme_encontrado

        nova_sala = sessao.sala
        sala_alterada = False
        if sala_numero is not None and sala_numero != sessao.sala.numero:
            sala_encontrada = self.buscar_sala(sala_numero)
            if sala_encontrada is None:
                raise ValueError(f"Sala {sala_numero} não encontrada.")
            if sessao.ingressos_vendidos:
                raise ValueError(
                    "Não é possível alterar a sala de uma sessão que já possui ingressos vendidos."
                )
            nova_sala = sala_encontrada
            sala_alterada = True

        novo_horario = sessao.horario
        if horario is not None:
            if not horario.strip():
                raise ValueError("O horário da sessão não pode ser vazio.")
            novo_horario = horario.strip()

        novo_preco = sessao.preco_base
        if preco_base is not None:
            if not math.isfinite(preco_base) or preco_base < 0:
                raise ValueError(
                    "O preço base da sessão deve ser um número válido e não negativo."
                )
            novo_preco = preco_base

        sessao.filme = novo_filme
        sessao.horario = novo_horario
        sessao.preco_base = novo_preco
        if sala_alterada:
            sessao.sala = nova_sala
            sessao.mapa_assentos = sessao._criar_mapa_vazio()

        return sessao

    def excluir_sessao(self, sessao_id: int) -> bool:
        for idx, sessao in enumerate(self.sessoes):
            if sessao.id == sessao_id:
                self.sessoes.pop(idx)
                return True
        return False

    #Ingressos e Relatório
    def vender_ingresso(
        self,
        sessao_id: int,
        assento: int,
        tipo_ingresso: str,
    ) -> Ingresso:
        sessao = self.buscar_sessao(sessao_id)
        if sessao is None:
            raise ValueError(f"Sessão com ID {sessao_id} não encontrada.")

        # Valida limites do assento antes de checar disponibilidade
        capacidade = sessao.sala.calcular_capacidade()
        if assento < 1 or assento > capacidade:
            raise ValueError(
                f"Assento inválido. Escolha um número entre 1 e {capacidade}."
            )
        if not sessao.verificar_assento_livre(assento):
            raise ValueError(f"O assento {assento} já está ocupado.")

        codigo = f"ING-{self._proximo_id_ingresso:04d}"
        tipo_normalizado = tipo_ingresso.strip().lower()

        if tipo_normalizado in ("1", "inteira"):
            ingresso: Ingresso = IngressoInteiro(
                codigo=codigo,
                assento=assento,
                preco_base=sessao.preco_base,
            )
        elif tipo_normalizado in ("2", "meia", "meia-entrada"):
            ingresso = IngressoMeia(
                codigo=codigo,
                assento=assento,
                preco_base=sessao.preco_base,
            )
        else:
            raise ValueError(
                "Tipo de ingresso inválido. Use 'inteira' ou 'meia'."
            )

        sessao.reservar_assento(assento)
        sessao.registrar_ingresso(ingresso)
        self._proximo_id_ingresso += 1
        return ingresso

    def gerar_relatorio_vendas(self) -> dict[str, float]:
        relatorio: dict[str, float] = {
            "Inteira": 0.0,
            "Meia-entrada": 0.0,
            "Total Geral": 0.0,
        }
        for sessao in self.sessoes:
            for ingresso in sessao.ingressos_vendidos:
                tipo = ingresso.obter_tipo()
                valor = ingresso.calcular_valor()
                relatorio[tipo] = relatorio.get(tipo, 0.0) + valor
                relatorio["Total Geral"] += valor
        return relatorio
