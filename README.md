# CompLytics — Análise de Desempenho em Computação (UFRN, 2022–2026)

Projeto final de Ciência de Dados utilizando dados abertos do SIGAA/UFRN, com foco nos cursos de graduação em Computação:
- Tecnologia da Informação (BTI) (`92127264`)
- Ciência da Computação (`2000013`)
- Engenharia de Computação — Natal (`2000026`) e Caicó (`181657650`)
- Engenharia de Software (`17848940`)
- Bacharelado em Inteligência Artificial (`178733979`, ingressantes 2026)
- Ciência de Dados (`185728896`, ingressantes 2026)

## Fontes de Dados (`dados.ufrn.br`)

Todos os dados originais são públicos e estão disponíveis no [Portal de Dados Abertos da UFRN (Grupo Ensino)](https://dados.ufrn.br/dataset?groups=ensino):

- **Matrículas em Componentes (`2022.1`–`2026.2`):** https://dados.ufrn.br/dataset/matriculas-componentes
- **Situações de Discentes (`2022.1`–`2026.2`):** https://dados.ufrn.br/dataset/situacoes-de-discentes
- **Cursos de Graduação:** https://dados.ufrn.br/dataset/cursos-de-graduacao

> **Nota sobre os dados:** a pasta `datasets/` não foi incluída no repositório porque os arquivos originais somam ~725 MB e ultrapassam o limite do GitHub. Em seu lugar, `data/computacao_raw/` guarda apenas o recorte bruto dos cursos de Computação (sem limpeza), gerado por `scripts/01_recorte_computacao.py`.

## Estrutura do Repositório

```text
.
├── .github/
│   └── workflows/
│       └── publish.yml                   # Publicação automática no GitHub Pages
├── .gitignore
├── README.md
├── _quarto.yml                           # Configuração do site Quarto
├── index.qmd                             # Página inicial do site
├── quartos/                              # Relatórios Quarto por etapa
│   ├── 01-limpeza.qmd                    # Auditoria inicial e limpeza das 3 tabelas
│   ├── 02-inferencia.qmd                 # EDA e testes estatísticos
│   ├── 03-modelos.qmd                    # Regressão e classificação
│   └── 04-clusterizacao.qmd              # PCA, K-Means e árvore substituta
├── styles.css                            # Tema customizado
├── _freeze/                              # Cache de execução para build rápido no CI
├── scripts/
│   └── 01_recorte_computacao.py          # Recorta os CSVs brutos para os cursos de Computação
├── data/
│   └── computacao_raw/                   # Recorte bruto e não limpo
│       ├── cursos_computacao.csv.gz
│       ├── matriculas_computacao_raw.csv.gz
│       └── situacoes_computacao_raw.csv.gz
└── datasets/                             # Dados brutos completos da UFRN (fora do Git / .gitignore)
    ├── cursos-de-graduacao.csv
    ├── matriculas/
    │   └── matriculas-2022.1.csv ... matriculas-2026.2.csv
    └── situacoes/
        └── situacoes-discentes-2022.1.csv ... situacoes-discentes-2026.2.csv
```

## Desenho Temporal
- **Treino e Validação Cruzada (`GroupKFold` por aluno):** `2022.1` a `2025.2` (regime regular pós-pandemia).
- **Teste Cego (*Out-of-Time*):** `2026.1 → 2026.2`.

## Tecnologias e Pré-requisitos

- **Python 3.10+**
- **Quarto CLI** (`quarto`) + **Jupyter** (`jupyter`) para renderizar os arquivos `.qmd`
- **Bibliotecas Python:**
  - Já utilizadas (`scripts/01_recorte_computacao.py` e `quartos/01-limpeza.qmd`): `pandas`, `numpy`
  - Previstas para as próximas etapas (inferência, visualização e ML): `numpy`, `scipy`, `matplotlib`, `seaborn`, `scikit-learn`

```bash
pip install pandas numpy scipy matplotlib seaborn scikit-learn jupyter
```

## Como Reproduzir

1. **Renderizar o site Quarto localmente:**  
  Os dados já estão em `data/computacao_raw/`. Na raiz do projeto, execute:
  ```bash
  quarto render
  ```
2. **Regerar o recorte a partir dos CSVs completos (opcional):**  
  Baixe os arquivos das fontes acima, organize em `datasets/` conforme a árvore acima e execute:
  ```bash
  python3 scripts/01_recorte_computacao.py
  ```

## Como Visualizar o Relatório Localmente

- **Modo interativo com atualização automática (recomendado):**  
  Na raiz do projeto, execute o servidor de pré-visualização do Quarto:
  ```bash
  quarto preview
  ```
  O navegador abrirá automaticamente com o site completo (e recarregará a cada alteração nos `.qmd` ou no `styles.css`).

- **Apenas servir o HTML já gerado em `_site/`:**  
  Caso já tenha rodado `quarto render`, você pode abrir um servidor HTTP local:
  ```bash
  python3 -m http.server -d _site 8000
  ```
  E acessar `http://localhost:8000` no navegador.
