from abc import ABC, abstractmethod


class Botao(ABC):
    @abstractmethod
    def clicar(self) -> None:
        """Executa a acao associada ao botao."""


class Janela(ABC):
    @abstractmethod
    def abrir(self) -> None:
        """Executa a acao associada a janela."""


class BotaoLight(Botao):
    def clicar(self) -> None:
        print("[Light] Botao clicado! (fundo branco, texto escuro)")


class JanelaLight(Janela):
    def abrir(self) -> None:
        print("[Light] Janela aberta! (interface clara, fundo #FFFFFF)")


class BotaoDark(Botao):
    def clicar(self) -> None:
        print("[Dark] Botao clicado! (fundo escuro, texto claro)")


class JanelaDark(Janela):
    def abrir(self) -> None:
        print("[Dark] Janela aberta! (interface escura, fundo #1E1E1E)")


class FabricaInterface(ABC):
    @abstractmethod
    def criar_botao(self) -> Botao:
        """Cria um botao compativel com o tema."""

    @abstractmethod
    def criar_janela(self) -> Janela:
        """Cria uma janela compativel com o tema."""


class FabricaLight(FabricaInterface):
    def criar_botao(self) -> Botao:
        return BotaoLight()

    def criar_janela(self) -> Janela:
        return JanelaLight()


class FabricaDark(FabricaInterface):
    def criar_botao(self) -> Botao:
        return BotaoDark()

    def criar_janela(self) -> Janela:
        return JanelaDark()
