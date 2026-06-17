from fabrica_interface import FabricaDark, FabricaInterface, FabricaLight
from gerenciador_tema import GerenciadorTema


LARGURA_BANNER = 55


def imprimir_banner(titulo: str) -> None:
    print("=" * LARGURA_BANNER)
    print(f"{titulo:^{LARGURA_BANNER}}")
    print("=" * LARGURA_BANNER)


def escolher_fabrica(tema: str) -> FabricaInterface:
    if tema == "Light":
        return FabricaLight()
    return FabricaDark()


def exibir_componentes(fabrica: FabricaInterface) -> None:
    botao = fabrica.criar_botao()
    janela = fabrica.criar_janela()

    print("\nComponentes criados:")
    botao.clicar()
    janela.abrir()


def demonstrar_singleton(gerenciador: GerenciadorTema) -> None:
    outro_gerenciador = GerenciadorTema()

    print("\nComprovacao do Singleton:")
    print(f"gerenciador -> id={id(gerenciador)}")
    print(f"outro_gerenciador -> id={id(outro_gerenciador)}")
    print(f"Mesma instancia? {gerenciador is outro_gerenciador}")

    print("\nAlternando tema para Light usando outro_gerenciador...")
    outro_gerenciador.definir_tema("Light")
    print(f"Tema visto por gerenciador: {gerenciador.obter_tema()}")
    print("As duas variaveis apontam para o mesmo objeto.")


def main() -> None:
    imprimir_banner("SISTEMA DE TEMAS - Singleton + Abstract Factory")

    gerenciador = GerenciadorTema()
    print(f"\nSingleton criado: {gerenciador!r}")

    gerenciador.definir_tema("Dark")
    tema_atual = gerenciador.obter_tema()
    print(f"Tema definido: {tema_atual}")

    fabrica = escolher_fabrica(tema_atual)
    print(f"Fabrica selecionada: {type(fabrica).__name__}")

    exibir_componentes(fabrica)
    demonstrar_singleton(gerenciador)

    print("\nExecutando a demonstracao em Light:")
    exibir_componentes(escolher_fabrica("Light"))

    imprimir_banner("Execucao concluida com sucesso!")


if __name__ == "__main__":
    main()
