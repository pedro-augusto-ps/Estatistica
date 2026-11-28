from scipy import stats
import math

def variancia_valor_padrao(n, var_amostral, alfa, h0, orientacao):
    """
    PARÂMETROS:
    n = amostra
    var_amostral: variância amostral
    alfa: 0.05
    h0: hipótese nula
    orientação: "bilateral", "direita", "esquerda"

    RETORNOS:
    Retorna um dict, porém deixei um print para facilitar.
    """
    gl = n - 1

    calculo = (n - 1) * var_amostral
    estatistica_de_teste = calculo / h0

    if orientacao == "bilateral":
        crit_inf = stats.chi2.ppf(alfa / 2, df=gl)
        crit_sup = stats.chi2.ppf(1 - alfa / 2, df=gl)
        rejeitar = estatistica_de_teste < crit_inf or estatistica_de_teste > crit_sup
        texto_critico = f"{crit_inf} e {crit_sup}"
        h1 = "!="

    elif orientacao == "direita":
        critico = stats.chi2.ppf(1 - alfa, df=gl)
        rejeitar = estatistica_de_teste > critico
        texto_critico = f"{critico}"
        h1 = ">"

    elif orientacao == "esquerda":
        critico = stats.chi2.ppf(alfa, df=gl)
        rejeitar = estatistica_de_teste < critico
        texto_critico = f"{critico}"
        h1 = "<"
    else:
        raise ValueError("Orientação inválida!")
    
    if rejeitar:
        rejeitar = "Sim"
    else:
        rejeitar = "Não"

    print(f"Crítico: {texto_critico}")
    print(f"Estatística de teste: {estatistica_de_teste:.4f}")
    print(f"H0: sigma^2 = {h0}")
    print(f"H1: sigma^2 {h1} {h0}")
    print(f"Rejeitar: {rejeitar}")

    return {
        "h0": f"sigma^2 = {h0}",
        "h1": f"sigma^2 {h1} {h0}",
        "estatistica": estatistica_de_teste,
        "critico": texto_critico,
        "rejeitar": rejeitar,
    }

#variancia_valor_padrao(16, 25, 0.05, 12.5, "direita")

