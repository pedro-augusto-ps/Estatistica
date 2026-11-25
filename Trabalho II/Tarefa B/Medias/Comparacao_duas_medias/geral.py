from hip_variancia_conhecida import duas_medias_conhecidas
from hip_variancia_desconhecida import desconhecidas_iguais, desconhecidas_diferentes

def teste_duas_medias(n1, n2, x1, x2, alfa, orientacao, sigma1=None, sigma2=None, var_amostral1=None, var_amostral2=None):
    if sigma1 is not None and sigma2 is not None and var_amostral1 is not None and var_amostral2 is not None:
        raise ValueError("Dados excedentes!")

    if sigma1 is None and sigma2 is None and var_amostral1 is None and var_amostral2 is None:
        raise ValueError("Dados faltantes!")
    
    if sigma1 is not None and sigma2 is not None and var_amostral1 is None and var_amostral2 is None:
        return duas_medias_conhecidas(n1, n2, x1, x2, alfa, orientacao, sigma1, sigma2)    
    if var_amostral1 is not None and var_amostral2 is not None and sigma1 is None and sigma2 is None and var_amostral1 != var_amostral2: 
        return desconhecidas_diferentes(n1, n2, x1, x2, alfa, orientacao, var_amostral1, var_amostral2)  
    if var_amostral1 is not None and var_amostral2 is not None and sigma1 is None and sigma2 is None and var_amostral1 == var_amostral2: 
        return desconhecidas_iguais(n1, n2, x1, x2, alfa, orientacao, var_amostral1, var_amostral2) 

    else:
        print("Confira seus dados, são bastante parâmetros e casos!")
        return

teste_duas_medias(n1=12, n2=10, x1=54.0, x2=50.0, alfa=0.05,
                  orientacao="bilateral", var_amostral1=4.2, var_amostral2=3.8)
# Crítico: 2.0930 | Estatística: 4.6816 | Rejeitar: Sim
print("-"* 100)
teste_duas_medias(n1=12, n2=10, x1=54.0, x2=50.0, alfa=0.05,
                  orientacao="esquerda", var_amostral1=4.2, var_amostral2=3.8)
# Crítico: -1.7291 | Estatística: 4.6816 | Rejeitar: Não
print("-"* 100)
teste_duas_medias(n1=12, n2=10, x1=51.0, x2=50.0, alfa=0.05,
                  orientacao="bilateral", var_amostral1=4.2, var_amostral2=3.8)
# Crítico: 2.0930 | Estatística: 1.1704 | Rejeitar: Não
print("-"* 100)
teste_duas_medias(n1=12, n2=15, x1=38.5, x2=34.0, alfa=0.05,
                  orientacao="bilateral", var_amostral1=4.2, var_amostral2=7.5)
# Crítico: 2.0639 | Estatística: 4.8809 | Rejeitar: Sim