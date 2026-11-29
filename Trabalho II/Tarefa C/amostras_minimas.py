from scipy import stats
import math

#Utilizei IA para ajudar com este código
def tamanho_minimo_amostra(mu0, mu1, sigma, alfa, beta, orientacao):
    """Calcula o tamanho mínimo da amostra para os erros tipo I e II.

    PARÂMETROS:
    mu0 = média da hipótese nula 
    mu1 = média verdadeira que se quer detectar 
    sigma = desvio padrão populacional
    alfa = 0.05
    beta = 0.10
    orientação: "bilateral", "esquerda", "direita"

    RETORNOS:
    Retorna um dict, porém deixei um print para facilitar.
    O n mínimo é arredondado SEMPRE para cima.
    """
    if mu0 == mu1:
        raise ValueError("mu0 e mu1 precisam ser diferentes!")

    if orientacao == "bilateral":
        z_alfa = stats.norm.ppf(1 - alfa / 2)
        h1 = "!="
    elif orientacao == "direita":
        z_alfa = stats.norm.ppf(1 - alfa)
        h1 = ">"
    elif orientacao == "esquerda":
        z_alfa = stats.norm.ppf(1 - alfa)
        h1 = "<"
    else:
        raise ValueError("Orientação inválida!")

    z_beta = stats.norm.ppf(1 - beta)
    n_minimo = math.ceil(((z_alfa + z_beta) * sigma / (mu1 - mu0)) ** 2)

    print(f"H0: u = {mu0}")
    print(f"H1: u {h1} {mu0}")
    print(f"z alfa: {z_alfa:.4f}")
    print(f"z beta: {z_beta:.4f}")
    print(f"Tamanho mínimo da amostra: {n_minimo}")

    return {
        "h0": f"u = {mu0}",
        "h1": f"u {h1} {mu0}",
        "z_alfa": z_alfa,
        "z_beta": z_beta,
        "n_minimo": n_minimo,
    }
