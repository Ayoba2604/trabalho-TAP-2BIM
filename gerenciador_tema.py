class GerenciadorTema:
    """Singleton que guarda o tema ativo da aplicacao."""

    _instancia = None
    _temas_validos = {"Light", "Dark"}

    def __new__(cls):
        if cls._instancia is None:
            instancia = super().__new__(cls)
            instancia._tema = "Light"
            cls._instancia = instancia
        return cls._instancia

    def definir_tema(self, tema: str) -> None:
        tema_normalizado = self._normalizar_tema(tema)
        if tema_normalizado not in self._temas_validos:
            raise ValueError("Tema invalido. Use 'Light' ou 'Dark'.")
        self._tema = tema_normalizado

    def obter_tema(self) -> str:
        return self._tema

    @staticmethod
    def _normalizar_tema(tema: str) -> str:
        if not isinstance(tema, str):
            raise TypeError("Tema deve ser uma string.")
        return tema.strip().capitalize()

    def __repr__(self) -> str:
        return f"GerenciadorTema(tema={self._tema!r}, id={id(self)})"
