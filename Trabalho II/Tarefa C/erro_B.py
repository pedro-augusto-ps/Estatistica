#Calcular a probabilidade de ocorrência do erro tipo II (β)
#considerando hipóteses iniciais, região de aceitação e distribuição normal.

#Resumindo, calcular a chance de não rejeitar H0 quando ela é FALSA

import math
from scipy import stats

#Utilizei IA para ajudar com este código
def erro_tipo_II(n, sigma, mu0, mu1, alfa, orientacao):
    """Calcula a probabilidade do erro tipo II, rejeitar H0 quando ela é FALSA.

    PARÂMETROS:
    n = tamanho da amostra
    alfa = para calcular 5% use 0.05!
    orientação: "bilateral", "esquerda", "direita"
    mu0 = média da hipótese nula (H0: u = mu0)
    mu1 = média verdadeira para a qual o beta é calculado (do lado do H1)
    sigma = desvio padrão populacional


    RETORNOS:
    Retorna um dict, porém deixei um print para facilitar.
    """
    erro_padrao = sigma / math.sqrt(n)

    if orientacao == "bilateral":
        z_critico = stats.norm.ppf(1 - alfa / 2)
        limite_inf = mu0 - z_critico * erro_padrao
        limite_sup = mu0 + z_critico * erro_padrao
        texto_regiao = f"{limite_inf:.4f} <= média amostral <= {limite_sup:.4f}"
        h1 = "!="
    elif orientacao == "direita":
        z_critico = stats.norm.ppf(1 - alfa)
        limite_inf = -math.inf
        limite_sup = mu0 + z_critico * erro_padrao
        texto_regiao = f"média amostral <= {limite_sup:.4f}"
        h1 = ">"
    elif orientacao == "esquerda":
        z_critico = -stats.norm.ppf(1 - alfa) #Teste para esquerda
        limite_inf = mu0 + z_critico * erro_padrao
        limite_sup = math.inf
        texto_regiao = f"média amostral >= {limite_inf:.4f}"
        h1 = "<"
    else:
        raise ValueError("Orientação inválida!")


    beta = (stats.norm.cdf(limite_sup, loc=mu1, scale=erro_padrao)
            - stats.norm.cdf(limite_inf, loc=mu1, scale=erro_padrao))
    poder = 1 - beta

    print(f"H0: u = {mu0}")
    print(f"H1: u {h1} {mu0}")
    print(f"Média verdadeira (mu1): {mu1}")
    print(f"Região de aceitação: {texto_regiao}")
    print(f"Erro tipo II (beta): {beta:.4f}")
    print(f"Poder do teste (1 - beta): {poder:.4f}")

    return {
        "h0": f"u = {mu0}",
        "h1": f"u {h1} {mu0}",
        "limite_inferior": limite_inf,
        "limite_superior": limite_sup,
        "beta": beta,
        "poder": poder,
    }