from hip_variancia_conhecida import duas_medias_conhecidas
from hip_variancia_desconhecida import desconhecidas_iguais, desconhecidas_diferentes

def teste_duas_medias(n1, n2, x1, x2, alfa, orientacao, sigma1=None, sigma2=None, var_amostral1=None, var_amostral2=None):
    """Essa função resolve casos de comparação entre duas médias.
    
    NOME E ORDEM DOS PARÂMETROS:
    [n1, n2, x1, x2, alfa, orientacao, sigma1, sigma2, var_amostral1, var_amostral2]
    Nota: alfa use valores assim: [EX: 0.05]

    COMO UTILIZAR: 
    1 - Chamada direta, porém precisa preencher todos os dados, os que não possui coloque None
    EXEMPLO:(12, 15, 38.5, 34.0, 0.05, "bilateral", None, None, 4.2, 7.5)

    2 - Chamada por variável na função
    EXEMPLO: teste_duas_medias(n1=12, n2=15, x1=38.5, x2=34.0, alfa=0.05, orientacao="bilateral", 
    var_amostral1=4.2, var_amostral2=7.5)
    
    ERROS:
    Erros de valores, números inválidos, informações faltantes, etc, são tratados com "Raise" 
    irá poluir um pouco seu terminal porém você conseguirá descobrir o motivo do erro (grande parte) 
    
    RETORNO:
    Um dict, mas você consegue observar a resposa pelo print, se deseja ou apagar.
    
    IMPORTANTE: USA WELCH PARA TUDO e os GL são arredodados para baixo."""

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

