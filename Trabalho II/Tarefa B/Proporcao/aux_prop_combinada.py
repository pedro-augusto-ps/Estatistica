import math
from scipy import stats

def proporcao_combinada(n1, n2, x1, x2):
    """Função auxiliar que calcula a proporção combinada"""
    calculo = (x1 + x2) / (n1 + n2)
    return calculo