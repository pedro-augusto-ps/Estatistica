import math
from scipy import stats
from aux_variancia_combinada import variancia_combinada

def desconhecidas_iguais(n1, n2, x1, x2, alfa, orientacao, var_amostral1, var_amostral2):

    gl = n1 + n2 - 2 #Graus de liberdade
    
    combinada = variancia_combinada(n1, n2, var_amostral1, var_amostral2)
    calculo = math.sqrt(1 / n1 + 1 / n2) #Parte inferior do cálculo (Denominador)
    calculo = math.sqrt(combinada) * calculo
    estatistica_de_teste = ((x1 - x2) - 0) / calculo

    if orientacao == "bilateral":
        t_critico = stats.t.ppf(1 - alfa / 2, df=gl)
        rejeitar = abs(estatistica_de_teste) > t_critico
        h1 = "!="
    elif orientacao == "direita":
        t_critico = stats.t.ppf(1 - alfa, df=gl)
        rejeitar = estatistica_de_teste > t_critico
        h1 = ">"
    elif orientacao == "esquerda":
        t_critico = stats.t.ppf(alfa, df=gl)
        rejeitar = estatistica_de_teste < t_critico
        h1 = "<"
    else:
        raise ValueError("Orientação inválida")
    if rejeitar:
        rejeitar = "Sim"
    else:
        rejeitar = "Não"

    print(f"Crítico: {t_critico:.4f}")
    print(f"Estatística de teste: {estatistica_de_teste:.4f}")
    print(f"H0: u1 - u2 = 0")
    print(f"H1: u1 - u2 {h1} 0") #Gambiara para decidir o símbolo
    print(f"Rejeitar: {rejeitar}")

    return {
        "h0": "u1 - u2 = 0",
        "h1": f"u1 - u2 {h1} 0",
        "estatistica": estatistica_de_teste,
        "critico": t_critico,
        "rejeitar": rejeitar,
    }

def desconhecidas_diferentes(n1, n2, x1, x2, alfa, orientacao, var_amostral1, var_amostral2):
    #Brutal.
    welch_superior = ((var_amostral1 / n1) + (var_amostral2 / n2)) ** 2
    welch_inferior = ((var_amostral1 / n1) ** 2) / (n1 - 1) + ((var_amostral2 / n2) ** 2) / (n2 - 1)
    welch = math.floor(welch_superior / welch_inferior) #math.floot arredonda para baixo
    
    calculo = (math.sqrt((var_amostral1 / n1) + (var_amostral2 / n2))) #Parte inferior do cálculo (Denominador)
    estatistica_de_teste = ((x1 - x2) - 0) / calculo

    if orientacao == "bilateral":
        t_critico = stats.t.ppf(1 - alfa / 2, df=welch)
        rejeitar = abs(estatistica_de_teste) > t_critico
        h1 = "!="
    elif orientacao == "direita":
        t_critico = stats.t.ppf(1 - alfa, df=welch)
        rejeitar = estatistica_de_teste > t_critico
        h1 = ">"
    elif orientacao == "esquerda":
        t_critico = stats.t.ppf(alfa, df=welch)
        rejeitar = estatistica_de_teste < t_critico
        h1 = "<"
    else:
        raise ValueError("Orientação inválida")
    if rejeitar:
        rejeitar = "Sim"
    else:
        rejeitar = "Não"

    print(f"Crítico: {t_critico:.4f}")
    print(f"Estatística de teste: {estatistica_de_teste:.4f}")
    print(f"H0: u1 - u2 = 0")
    print(f"H1: u1 - u2 {h1} 0") #Gambiara para decidir o símbolo
    print(f"Rejeitar: {rejeitar}")

    return {
        "h0": "u1 - u2 = 0",
        "h1": f"u1 - u2 {h1} 0",
        "estatistica": estatistica_de_teste,
        "critico": t_critico,
        "rejeitar": rejeitar,
    }
