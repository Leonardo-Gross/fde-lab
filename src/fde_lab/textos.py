"""Funções puras de texto, fáceis de testar sem input() nem print()."""

_TABELA_ACENTOS = str.maketrans(
    "áàãâäéèêëíìîïóòõôöúùûüçñÁÀÃÂÄÉÈÊËÍÌÎÏÓÒÕÔÖÚÙÛÜÇÑ",
    "aaaaaeeeeiiiiooooouuuucnAAAAAEEEEIIIIOOOOOUUUUCN",
)


def normalizar_acentos(texto: str) -> str:
    """Troca letras acentuadas pela versão sem acento."""
    return texto.translate(_TABELA_ACENTOS)


def contar_palavras(texto: str) -> int:
    """Conta palavras separadas por qualquer espaço em branco."""
    return len(texto.split())


def separar_frases(paragrafo: str) -> list[str]:
    """Divide o parágrafo nos pontos finais e descarta trechos vazios."""
    return [frase.strip() for frase in paragrafo.split(".") if frase.strip()]
