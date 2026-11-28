from scipy import stats
import math

def prop_valor_padrao(n, x, alfa, h0, orientacao):
    """
    PARÂMETROS:
    n = amostra
    x: sucessos
    alfa: 0.05
    h0: hipótese nula
    orientação: "bilateral", "direita", "esquerda"

    RETORNOS:
    Retorna um dict, porém deixei um print para facilitar.
    """

    p_chapeu = x / n

    #Checagem das restrições:
    if n * h0 < 5:
        raise ValueError("Não atende o requisito de: n * h0 >= 5")
        
    if n * (1 - h0) < 5:
        raise ValueError("Não atende o requisito de: n * (1 - h0) >= 5")

    erro_padrao = math.sqrt(h0 * (1 - h0) / n)
    estatistica_de_teste = (p_chapeu - h0) / erro_padrao

    if orientacao == "bilateral":
        z_critico = stats.norm.ppf(1 - alfa / 2) 
        rejeitar = abs(estatistica_de_teste) > z_critico
        h1 = "!=" #Se for bilateral, vai ficar com o sinal de diferente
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
    print(f"H0: p = {h0}")
    print(f"H1: p {h1} {h0}")
    print(f"Rejeitar: {rejeitar}")

    return {
        "h0": f"p = {h0}",
        "h1": f"p {h1} {h0}",
        "estatistica": estatistica_de_teste,
        "critico": z_critico,
        "rejeitar": rejeitar,
    }

# prop_valor_padrao(200, 70, 0.05, 0.30, "direita")