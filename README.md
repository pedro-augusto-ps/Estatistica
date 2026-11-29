# Trabalho de PROBABILIDADE E ESTATÍSTICA

Repositório para os conteúdos de probabilidade e estatística, dividido em **duas partes**:

- **Parte 1:** Trabalho I, 19 exercícios (P1 a P19) e página HTML/CSS que para exibição.
- **Parte 2:** Trabalho II, com as funções estatísticas (intervalos de confiança, testes de hipóteses, erro tipo II e tamanho de amostra).
- ## Sumário

  - [Parte 1 – Trabalho I: Exercícios P1 a P19](#trabalho-i-exercícios-p1-a-p19)
    - [Objetivo](#objetivo)
    - [Requisitos](#requisitos)
  - [Parte 2 – Trabalho II: Funções estatísticas](#trabalho-ii-funções-estatísticas)
    - [Dependências e como rodar](#dependências-e-como-rodar)
    - [Convenções gerais](#convenções-gerais)
    - [Tarefa A – Intervalos de confiança](#tarefa-a--intervalos-de-confiança)
    - [Tarefa B – Testes de hipóteses](#tarefa-b--testes-de-hipóteses)
    - [Tarefa C – Erro e tamanho de amostra](#tarefa-c--erro-tipo-ii-e-tamanho-de-amostra)
    - [Observações](#observações)
  - [Tecnologias utilizadas](#tecnologias-utilizadas)
  - [Autor](#autor)

---

# TRABALHO I, Exercícios P1 a P19

## Objetivo

- P1 a P19 -> 19 exercícios de Probabilidade e Estatística
- exibicao/: Página em HTML e CSS para poder baixar os exercícios (Se aberta em um servidor local LIVE-SERVER)

```
Estatística/
├── exibicao/
│   └── index.html <- Visualizar a página
├── P1.py
├── P2.py
├── ...
└── P19.py
```

## Requisitos

NUMPY (Obrigatório)

* pip install numpy

Live-Server (OPCIONAL)

* Extensão do VSCODE

---

# TRABALHO II: Funções estatísticas

Funções desenvolvidas em PYTHON para INTERVALOS DE CONFIANÇA, TESTE DE HIPÓTESES, ERROS e AMOSTRAS MÍNIMAS.

## Dependências e como rodar

- **Python 3.8+**
- **scipy**

```bash
pip install scipy
```

Depois é só criar um arquivo dentro de `Trabalho_II/` e importar a função desejada, por exemplo:

```python
from intervalos_confianca import IC_geral

IC_geral(amostra=81, confianca=0.95, media_amostral=346, variancia_populacional=20.25)
```

## Convenções gerais

Algumas convenções gerais, praticamente todas funções estão padronizadas.

| Termo                         | Como usar                                                          |
| ----------------------------- | ------------------------------------------------------------------ |
| `confianca`                 | Nível de confiança **entre 0 e 1**. EX: 95% → `0.95`    |
| `alfa`                      | Nível de significância **entre 0 e 1**. EX: 5% → `0.05` |
| `orientacao`                | `"bilateral"`, `"direita"` ou `"esquerda"`                  |
| `variancia_...`             | É a **variância**                                         |
| `desvio_...` / `sigma...` | É o **desvio padrão** (σ ou s)                            |

Retornos:

- **ICs**: `distribuicao`, `estimativa`, `margem`, `limite_inferior`, `limite_superior`.
- **HIPÓTESES**: `h0`, `h1`, `estatistica`, `critico`, `rejeitar`.

---

## Tarefa A – Intervalos de confiança

Estrutura da tarefa A, em caso de dúvidas, as DOCSTRINGS possúem informações adicionais.

<img alt="Mapa dos arquivos da Tarefa A" src="Imagens/mapa_a.png" width="460">

---

## Tarefa B – Testes de hipóteses

Estrutura da tarefa B, em caso de dúvidas, as DOCSTRINGS possúem informações adicionais.

<img src="Imagens/mapa_b.png" alt="Mapa dos arquivos da Tarefa B" width="560">

---

## Tarefa C – Erro e tamanho de amostra

Estrutura da tarefa C, em caso de dúvidas, as DOCSTRINGS possúem informações adicionais.

<img src="Imagens/mapa_c.png" alt="Mapa dos arquivos da Tarefa C" width="460">

## Observações

* Não possuí menu, você importa e chama as funções manualmente.
* Elas exibem os resultados atráves de um print, porém também retornam um DICT.
* Todas funções possuem um **DOCSTRING** próprio, explicandos os parâmetros e informações adicionais.
* Seleção automática de distribuição: nos ICs de média, n > 30 usa Z e n <= 30 usa T.
* Claude utilizado para tirar dúvidas, especialmente sobre o funcionamento das bibliotecas, geração do README base e dúvidas sobre a tarefa C.

---

# Tecnologias utilizadas

- Python (NumPy, SciPy)
- HTML5 e CSS3

# Autor

Pedro Augusto Posso, estudante de Ciência da Computação.

- GitHub: [pedro-augusto-ps](https://github.com/pedro-augusto-ps)
- LinkedIn: [Pedro Augusto Posso](https://www.linkedin.com/in/pedro-augusto-posso-82a838349/)
