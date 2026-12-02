import math

from cinema import Cinema


class Menu:
    def __init__(self, cinema: Cinema) -> None:
        self.cinema = cinema

    #Helpers de entrada
    def _ler_texto(self, prompt: str, obrigatorio: bool = True) -> str:
        while True:
            valor = input(prompt).strip()
            if valor or not obrigatorio:
                return valor
            print("Entrada inválida. Este campo não pode ficar vazio.")

    def _ler_inteiro(
        self,
        prompt: str,
        minimo: int | None = None,
        permitir_vazio: bool = False,
    ) -> int | None:
        while True:
            texto = input(prompt).strip()
            if not texto and permitir_vazio:
                return None
            try:
                valor = int(texto)
            except ValueError:
                print("Entrada inválida. Digite um número inteiro.")
                continue
            if minimo is not None and valor < minimo:
                print(f"Valor inválido. Digite um número maior ou igual a {minimo}.")
                continue
            return valor

    def _ler_float(
        self,
        prompt: str,
        minimo: float | None = None,
        permitir_vazio: bool = False,
    ) -> float | None:
        while True:
            texto = input(prompt).strip().replace(",", ".")
            if not texto and permitir_vazio:
                return None
            try:
                valor = float(texto)
            except ValueError:
                print("Entrada inválida. Digite um número válido (ex: 30.00).")
                continue
            if not math.isfinite(valor):
                print("Entrada inválida. Digite um número válido (ex: 30.00).")
                continue
            if minimo is not None and valor < minimo:
                print(f"Valor inválido. Digite um valor maior ou igual a {minimo:.2f}.")
                continue
            return valor

    def _confirmar_cadastro(self, dados: dict[str, object]) -> bool:
        print("\nAtenção: todos os cadastros são finais (não podem ser editados ou excluídos).")
        for campo, valor in dados.items():
            print(f"  - {campo}: {valor}")

        while True:
            resposta = input(
                "\nVocê tem certeza que todos os dados estão corretos? (S/N): "
            ).strip().lower()
            if resposta in ("s", "sim"):
                return True
            if resposta in ("n", "nao", "não"):
                return False
            print("Resposta inválida. Digite S para confirmar ou N para cancelar.")

    #Loop principal
    def executar(self) -> None:
        while True:
            print("\n" + "=" * 40)
            print(f"SISTEMA DE CINEMA - {self.cinema.nome.upper()}".center(40))
            print("=" * 40)
            print("1. Gerenciar Filmes (Catálogo)")
            print("2. Gerenciar Salas")
            print("3. Gerenciar Sessões")
            print("4. Vender Ingresso")
            print("5. Relatório de Vendas")
            print("0. Sair")

            opcao = input("\nEscolha uma opção: ").strip()

            if opcao == "1":
                self._menu_filmes()
            elif opcao == "2":
                self._menu_salas()
            elif opcao == "3":
                self._menu_sessoes()
            elif opcao == "4":
                self._vender_ingresso()
            elif opcao == "5":
                self._exibir_relatorio()
            elif opcao == "0":
                print("\nEncerrando o sistema. Até logo!")
                break
            else:
                print("Opção inválida. Tente novamente.")

    #Submenu Filmes
    def _menu_filmes(self) -> None:
        while True:
            print("\n--- GERENCIAR FILMES ---")
            print("1. Cadastrar filme")
            print("2. Listar filmes")
            print("0. Voltar")

            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                self._cadastrar_filme()
            elif opcao == "2":
                self._listar_filmes()
            elif opcao == "0":
                break
            else:
                print("Opção inválida.")

    def _cadastrar_filme(self) -> None:
        print("\n--- CADASTRAR FILME ---")
        titulo = self._ler_texto("Título: ")
        genero = self._ler_texto("Gênero: ")
        duracao = self._ler_inteiro("Duração (em minutos): ", minimo=1)
        classificacao = self._ler_texto("Classificação indicativa (ex: Livre, 12, 16): ")

        if not self._confirmar_cadastro(
            {
                "Título": titulo,
                "Gênero": genero,
                "Duração": f"{duracao} min",
                "Classificação indicativa": classificacao,
            }
        ):
            print("\nCadastro cancelado.")
            return

        try:
            filme = self.cinema.cadastrar_filme(
                titulo=titulo,
                genero=genero,
                duracao_min=duracao,  # type: ignore[arg-type]
                classificacao=classificacao,
            )
            print(f"\nFilme cadastrado com sucesso!\n{filme.exibir_info()}")
        except ValueError as erro:
            print(f"\nErro ao cadastrar filme: {erro}")

    def _listar_filmes(self) -> None:
        print("\n--- CATÁLOGO DE FILMES ---")
        filmes = self.cinema.listar_filmes()
        if not filmes:
            print("Nenhum filme cadastrado.")
            return
        for filme in filmes:
            print(filme.exibir_info())

    #Submenu Salas
    def _menu_salas(self) -> None:
        while True:
            print("\n--- GERENCIAR SALAS ---")
            print("1. Cadastrar sala")
            print("2. Listar salas")
            print("0. Voltar")

            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                self._cadastrar_sala()
            elif opcao == "2":
                self._listar_salas()
            elif opcao == "0":
                break
            else:
                print("Opção inválida.")

    def _cadastrar_sala(self) -> None:
        print("\n--- CADASTRAR SALA ---")
        numero = self._ler_inteiro("Número da sala: ", minimo=1)
        fileiras = self._ler_inteiro("Número de fileiras: ", minimo=1)
        colunas = self._ler_inteiro("Cadeiras por fileira: ", minimo=1)

        capacidade = fileiras * colunas
        if not self._confirmar_cadastro(
            {
                "Número da sala": numero,
                "Número de fileiras": fileiras,
                "Cadeiras por fileira": colunas,
                "Capacidade total": f"{capacidade} lugares",
            }
        ):
            print("\nCadastro cancelado.")
            return

        try:
            sala = self.cinema.cadastrar_sala(
                numero=numero,  # type: ignore[arg-type]
                fileiras=fileiras,  # type: ignore[arg-type]
                colunas=colunas,  # type: ignore[arg-type]
            )
            print(f"\nSala cadastrada com sucesso!\n{sala.exibir_info()}")
        except ValueError as erro:
            print(f"\nErro ao cadastrar sala: {erro}")

    def _listar_salas(self) -> None:
        print("\n--- SALAS CADASTRADAS ---")
        salas = self.cinema.listar_salas()
        if not salas:
            print("Nenhuma sala cadastrada.")
            return
        for sala in salas:
            print(sala.exibir_info())

    #Submenu Sessões
    def _menu_sessoes(self) -> None:
        while True:
            print("\n--- GERENCIAR SESSÕES ---")
            print("1. Criar sessão")
            print("2. Consultar sessão (com mapa de assentos)")
            print("3. Editar sessão")
            print("4. Excluir sessão")
            print("0. Voltar")

            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                self._criar_sessao()
            elif opcao == "2":
                self._consultar_sessoes()
            elif opcao == "3":
                self._editar_sessao()
            elif opcao == "4":
                self._excluir_sessao()
            elif opcao == "0":
                break
            else:
                print("Opção inválida.")

    def _criar_sessao(self) -> None:
        print("\n--- CRIAR SESSÃO ---")
        if not self.cinema.listar_filmes():
            print("Cadastre pelo menos um filme antes de criar uma sessão.")
            return
        if not self.cinema.listar_salas():
            print("Cadastre pelo menos uma sala antes de criar uma sessão.")
            return

        self._listar_filmes()
        filme_id = self._ler_inteiro("\nDigite o ID do filme: ", minimo=1)

        self._listar_salas()
        sala_numero = self._ler_inteiro("\nDigite o número da sala: ", minimo=1)

        horario = self._ler_texto("Horário da sessão (ex: 19:30): ")
        preco_base = self._ler_float("Preço base do ingresso (R$): ", minimo=0.0)

        try:
            sessao = self.cinema.criar_sessao(
                filme_id=filme_id,  # type: ignore[arg-type]
                sala_numero=sala_numero,  # type: ignore[arg-type]
                horario=horario,
                preco_base=preco_base,  # type: ignore[arg-type]
            )
            print(f"\nSessão criada com sucesso!\n{sessao.exibir_info()}")
        except ValueError as erro:
            print(f"\nErro ao criar sessão: {erro}")

    def _consultar_sessoes(self) -> None:
        print("\n--- CONSULTAR SESSÕES ---")
        sessoes = self.cinema.consultar_sessoes()
        if not sessoes:
            print("Nenhuma sessão cadastrada.")
            return

        for sessao in sessoes:
            print(sessao.exibir_info())

        sessao_id = self._ler_inteiro(
            "\nDigite o ID da sessão para ver o mapa de assentos (ou Enter para exibir todas): ",
            minimo=1,
            permitir_vazio=True,
        )

        if sessao_id is None:
            for sessao in sessoes:
                print("\n" + sessao.exibir_info())
                print(sessao.exibir_mapa_assentos())
        else:
            sessao = self.cinema.buscar_sessao(sessao_id)
            if sessao is None:
                print(f"Sessão com ID {sessao_id} não encontrada.")
                return
            print("\n" + sessao.exibir_info())
            print(sessao.exibir_mapa_assentos())

    def _editar_sessao(self) -> None:
        print("\n--- EDITAR SESSÃO ---")
        sessoes = self.cinema.consultar_sessoes()
        if not sessoes:
            print("Nenhuma sessão cadastrada.")
            return

        for sessao in sessoes:
            print(sessao.exibir_info())

        sessao_id = self._ler_inteiro("\nDigite o ID da sessão que deseja editar: ", minimo=1)
        sessao = self.cinema.buscar_sessao(sessao_id)  # type: ignore[arg-type]
        if sessao is None:
            print(f"Sessão com ID {sessao_id} não encontrada.")
            return

        print("\nDeixe em branco e pressione Enter para manter o valor atual.")

        self._listar_filmes()
        novo_filme_id = self._ler_inteiro(
            f"Novo ID do filme (atual: {sessao.filme.id}): ",
            minimo=1,
            permitir_vazio=True,
        )

        self._listar_salas()
        nova_sala_num = self._ler_inteiro(
            f"Novo número da sala (atual: {sessao.sala.numero}): ",
            minimo=1,
            permitir_vazio=True,
        )

        novo_horario_txt = self._ler_texto(
            f"Novo horário (atual: {sessao.horario}): ",
            obrigatorio=False,
        )
        novo_horario = novo_horario_txt if novo_horario_txt else None

        novo_preco = self._ler_float(
            f"Novo preço base (atual: R$ {sessao.preco_base:.2f}): ",
            minimo=0.0,
            permitir_vazio=True,
        )

        try:
            sessao_atualizada = self.cinema.editar_sessao(
                sessao_id=sessao_id,  # type: ignore[arg-type]
                filme_id=novo_filme_id,
                sala_numero=nova_sala_num,
                horario=novo_horario,
                preco_base=novo_preco,
            )
            print(f"\nSessão atualizada com sucesso!\n{sessao_atualizada.exibir_info()}")
        except ValueError as erro:
            print(f"\nErro ao editar sessão: {erro}")

    def _excluir_sessao(self) -> None:
        print("\n--- EXCLUIR SESSÃO ---")
        sessoes = self.cinema.consultar_sessoes()
        if not sessoes:
            print("Nenhuma sessão cadastrada.")
            return

        for sessao in sessoes:
            print(sessao.exibir_info())

        sessao_id = self._ler_inteiro("\nDigite o ID da sessão que deseja excluir: ", minimo=1)
        if self.cinema.excluir_sessao(sessao_id):  # type: ignore[arg-type]
            print(f"Sessão {sessao_id} excluída com sucesso!")
        else:
            print(f"Sessão com ID {sessao_id} não encontrada.")

    # --- Venda de Ingresso ---
    def _vender_ingresso(self) -> None:
        print("\n--- VENDER INGRESSO ---")
        sessoes = self.cinema.consultar_sessoes()
        if not sessoes:
            print("Nenhuma sessão disponível para venda.")
            return

        for sessao in sessoes:
            print(sessao.exibir_info())

        sessao_id = self._ler_inteiro("\nDigite o ID da sessão: ", minimo=1)
        sessao = self.cinema.buscar_sessao(sessao_id)  # type: ignore[arg-type]
        if sessao is None:
            print(f"Sessão com ID {sessao_id} não encontrada.")
            return

        print("\n" + sessao.exibir_info())
        print(sessao.exibir_mapa_assentos())

        if sessao.contar_assentos_livres() == 0:
            print("\nEsta sessão está lotada!")
            return

        capacidade = sessao.sala.calcular_capacidade()
        while True:
            assento = self._ler_inteiro(
                "\nDigite o número do assento desejado (ou 0 para cancelar): ",
                minimo=0,
            )
            if assento == 0:
                print("Venda cancelada.")
                return
            if assento > capacidade:  # type: ignore[operator]
                print(f"Assento inválido. Escolha um número entre 1 e {capacidade}.")
                continue
            if not sessao.verificar_assento_livre(assento):  # type: ignore[arg-type]
                print(f"O assento {assento} já está ocupado. Escolha outro assento.")
                continue
            break

        print("Tipo de ingresso:")
        print(f"1. Inteira (R$ {sessao.preco_base:.2f})")
        print(f"2. Meia-entrada (R$ {sessao.preco_base * 0.5:.2f})")
        while True:
            tipo_ingresso = self._ler_texto("Escolha o tipo (1 ou 2): ")
            if tipo_ingresso.strip().lower() in ("1", "inteira", "2", "meia", "meia-entrada"):
                break
            print("Tipo de ingresso inválido. Escolha 1 (Inteira) ou 2 (Meia-entrada).")

        try:
            ingresso = self.cinema.vender_ingresso(
                sessao_id=sessao_id,  # type: ignore[arg-type]
                assento=assento,  # type: ignore[arg-type]
                tipo_ingresso=tipo_ingresso,
            )
            print("\nVenda realizada com sucesso!")
            print(ingresso.exibir_comprovante())
            print("\nMapa atualizado:")
            print(sessao.exibir_mapa_assentos())
        except ValueError as erro:
            print(f"\nErro ao vender ingresso: {erro}")

    #Relatório de Vendas
    def _exibir_relatorio(self) -> None:
        print("\n--- RELATÓRIO DE VENDAS ---")
        relatorio = self.cinema.gerar_relatorio_vendas()
        for categoria, valor in relatorio.items():
            print(f"{categoria}: R$ {valor:.2f}")

        sessoes = self.cinema.consultar_sessoes()
        if sessoes:
            print("\nFaturamento por sessão:")
            for sessao in sessoes:
                print(
                    f"  Sessão {sessao.id} ({sessao.filme.titulo} - {sessao.horario}): "
                    f"{len(sessao.ingressos_vendidos)} ingresso(s) | "
                    f"R$ {sessao.calcular_faturamento():.2f}"
                )
