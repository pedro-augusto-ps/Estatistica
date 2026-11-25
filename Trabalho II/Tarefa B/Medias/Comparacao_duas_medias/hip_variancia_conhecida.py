import math
from scipy import stats

def duas_medias_conhecidas(n1, n2, x1, x2, alfa, orientacao, sigma1, sigma2):
    """Função resolve questões com duas variancias POPULACIONAIS conhecidas
    PARÂMETROS:
    n1, n2 = amostras
    sigma1, sigma2 = desvios padrões populacionais, elevados ao quadrado viram variâncias
    x1, x2 = médias amostrais
    alfa = para calcular 4% use 0.04!
    orientação: "bilateral", "esquerda", "direita"

    RETORNOS:
    Retorna um dict, porém deixei um print para facilitar.
    """
    calculo = ((sigma1 ** 2) / n1) + ((sigma2 ** 2) / n2)
    calculo = math.sqrt(calculo)

    estatistica_de_teste = ((x1 - x2) - 0) / calculo

    if orientacao == "bilateral":
        z_critico = stats.norm.ppf(1 - alfa / 2)
        rejeitar = abs(estatistica_de_teste) > z_critico #Retorna True(rejeitou) ou False
        h1 = "!="
    elif orientacao == "direita":
        z_critico = stats.norm.ppf(1 - alfa)
        rejeitar = estatistica_de_teste > z_critico
        h1 = ">"
    elif orientacao == "esquerda":
        z_critico = -stats.norm.ppf(1 - alfa) #Teste para esquerda
        rejeitar = estatistica_de_teste < z_critico
        h1 = "<"
    else:
        raise ValueError("Orientação inválida")
    if rejeitar:
        rejeitar = "Sim"
    else:
        rejeitar = "Não"

    print(f"Crítico: {z_critico:.4f}")
    print(f"Estatística de teste: {estatistica_de_teste:.4f}")
    print(f"H0: u1 - u2 = 0")
    print(f"H1: u1 - u2 {h1} 0") #Gambiara para decidir o símbolo
    print(f"Rejeitar: {rejeitar}")

    return {
        "h0": "u1 - u2 = 0",
        "h1": f"u1 - u2 {h1} 0",
        "estatistica": estatistica_de_teste,
        "critico": z_critico,
        "rejeitar": rejeitar,
    }
