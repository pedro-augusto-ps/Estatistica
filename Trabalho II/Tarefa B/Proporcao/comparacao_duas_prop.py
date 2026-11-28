import math
from scipy import stats
from aux_prop_combinada import proporcao_combinada

def comparacao_entre_proporcoes(n1, n2, x1, x2, alfa, orientacao):
    """
    PARÂMETROS:
    n1, n2 = amostras
    x1, x2 = número de sucessos 
    alfa = 0.05 por exemplo
    orientacao = "bilateral", "direita" e "esquerda"

    RETORNOS:
    Retorna um dict com h0, h1, estatistica, critico e rejeitar,
    porém deixei um print para facilitar.
    """

    p_chapeu1 = x1 / n1
    p_chapeu2 = x2 / n2
    p_combinado = proporcao_combinada(n1, n2, x1, x2)

    #restrições
    if n1 * p_combinado < 5:
        raise ValueError("Não atende os requisitos!")
    if n1 * (1 - p_combinado) < 5:
        raise ValueError("Não atende os requisitos!")
    if n2 * p_combinado < 5:
        raise ValueError("Não atende os requisitos!")
    if n2 * (1 - p_combinado) < 5:
        raise ValueError("Não atende os requisitos!")

    calculo_inferior = math.sqrt(p_combinado * (1 - p_combinado) * ((1 / n1) + (1 / n2)))
    estatistica_de_teste = (p_chapeu1 - p_chapeu2) / calculo_inferior

    if orientacao == "bilateral":
        z_critico = stats.norm.ppf(1 - alfa / 2)
        rejeitar = abs(estatistica_de_teste) > z_critico
        h1 = "!="
    elif orientacao == "direita":
        z_critico = stats.norm.ppf(1 - alfa)
        rejeitar = estatistica_de_teste > z_critico
        h1 = ">"
    elif orientacao == "esquerda":
        z_critico = -stats.norm.ppf(1 - alfa)
        rejeitar = estatistica_de_teste < z_critico
        h1 = "<"
    else:
        raise ValueError("Orientação inválida!")

    if rejeitar:
        rejeitar = "Sim"
    else:
        rejeitar = "Não"

    print(f"Crítico: {z_critico:.4f}")
    print(f"Estatística de teste: {estatistica_de_teste:.4f}")
    print(f"H0: p1 = p2")
    print(f"H1: p1 {h1} p2")
    print(f"Rejeitar: {rejeitar}")

    return {
        "h0": "p1 = p2",
        "h1": f"p1 {h1} p2",
        "estatistica": estatistica_de_teste,
        "critico": z_critico,
        "rejeitar": rejeitar,
    }

#comparacao_entre_proporcoes(n1=200, n2=250, x1=120, x2=125, alfa=0.05, orientacao="bilateral")