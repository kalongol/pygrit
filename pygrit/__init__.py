"""pygrit — test-lab harness.

Descobre e executa automaticamente casos de teste a partir de módulos
``test_*.py`` ou de uma lista explícita de casos. Zero dependências no
tempo de execução; pytest (dev) só para rodar os próprios testes do pygrit.

Uso:

    pygrit                          # roda todos os testes em .
    pygrit caminho/para/tests       # roda os testes no diretório

Ou, programmaticamente:

    from pygrit.all_tests import discover
    from pygrit.test_lab.lab import TestLab

    lab = TestLab(discover("tests"))
    summary = lab.run()
    print(summary.text)
"""

from pygrit.all_tests import discover
from pygrit.test_lab.lab import Summary, TestLab

__all__ = ["TestLab", "Summary", "discover"]
__version__ = "0.1.0"
