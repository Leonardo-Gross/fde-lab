from fde_lab.textos import contar_palavras, normalizar_acentos, separar_frases


def test_normalizar_acentos_minusculas() -> None:
    assert normalizar_acentos("ação") == "acao"


def test_normalizar_acentos_maiusculas() -> None:
    assert normalizar_acentos("AÇÃO") == "ACAO"


def test_normalizar_acentos_sem_acento() -> None:
    assert normalizar_acentos("python") == "python"


def test_contar_palavras() -> None:
    assert contar_palavras("uma duas tres") == 3


def test_contar_palavras_uma_palavra() -> None:
    assert contar_palavras("hello") == 1


def test_contar_palavras_vazio() -> None:
    assert contar_palavras("   ") == 0


def test_separar_frases() -> None:
    assert separar_frases("Olá mundo. Tudo bem.") == ["Olá mundo", "Tudo bem"]


def test_separar_frases_sem_ponto() -> None:
    assert separar_frases("só uma frase") == ["só uma frase"]
