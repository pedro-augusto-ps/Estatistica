from scipy import stats

def homogeneidade_entre_var(n1, n2, var_amostral1, var_amostral2, alfa, orientacao):
    """
    PARÂMETROS:
    n1, n2 = amostras
    var_amostral1, var_amostral2: variâncias amostrais
    alfa: 0.05
    orientação: "bilateral", "direita", "esquerda"

    RETORNOS:
    Retorna um dict, porém deixei um print para facilitar.
    """
    gl1 = n1 - 1
    gl2 = n2 - 1
    teste_f = var_amostral1 / var_amostral2

    if orientacao == "bilateral":
        crit_inf = stats.f.ppf(alfa / 2, gl1, gl2)
        crit_sup = stats.f.ppf(1 - alfa / 2, gl1, gl2)
        rejeitar = teste_f < crit_inf or teste_f > crit_sup
        texto_critico = f"{crit_inf} e {crit_sup}"
        h1 = "!="

    elif orientacao == "direita":
        critico = stats.f.ppf(1 - alfa, gl1, gl2)
        rejeitar = teste_f > critico
        texto_critico = critico
        h1 = ">"

    elif orientacao == "esquerda":
        critico = stats.f.ppf(alfa, gl1, gl2)
        rejeitar = teste_f < critico
        texto_critico = critico
        h1 = "<"
    else:
        raise ValueError("Orientação inválida!")

    if rejeitar:
        rejeitar = "Sim"
    else:
        rejeitar = "Não"

    print(f"Crítico: {texto_critico}")
    print(f"Estatística de teste: {teste_f:.4f}")
    print(f"H0: sigma1 ^2 = sigma2 ^2")
    print(f"H1: sigma1 ^2 {h1} sigma2 ^2")
    print(f"Rejeitar: {rejeitar}")

    return {
        "h0": f"sigma1 ^2 = sigma2 ^2",
        "h1": f"sigma1 ^2 {h1} sigma2 ^2",
        "estatistica": teste_f,
        "critico": texto_critico,
        "rejeitar": rejeitar,
    }

#homogeneidade_entre_var(n1=10, n2=13, var_amostral1=24.0, var_amostral2=10.0, alfa=0.05, orientacao='bilateral')