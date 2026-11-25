def variancia_combinada(n1, n2, s1, s2):
    """Função auxiliar para resolver casos com variância combinada!"""

    calculo = ((n1 - 1) * s1) + ((n2 - 1) * s2)
    resultado = calculo / (n1 + n2 - 2)

    return resultado