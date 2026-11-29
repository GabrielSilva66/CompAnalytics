# Análise de Desempenho e Evasão nos Cursos de Computação da UFRN (2022–2026)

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
├── .gitignore
├── README.md
├── limpeza_dados.qmd                     # Auditoria inicial e limpeza das 3 tabelas
├── scripts/
│   └── 01_recorte_computacao.py          # Recorta os CSVs brutos para os cursos de Computação
├── data/
│   └── computacao_raw/                   # Recorte bruto e não limpo 
│       ├── cursos_computacao.csv.gz
│       ├── matriculas_computacao_raw.csv.gz
│       └── situacoes_computacao_raw.csv.gz
└── datasets/                             # Dados brutos completos da UFRN
    ├── cursos-de-graduacao.csv
    ├── matriculas/
    │   └── matriculas-2022.1.csv ... matriculas-2026.2.csv
    └── situacoes/
        └── situacoes-discentes-2022.1.csv ... situacoes-discentes-2026.2.csv
```
## Tecnologias e Pré-requisitos

- **Python 3.10+**
- **Quarto CLI** (`quarto`) + **Jupyter** (`jupyter`) para renderizar o arquivo `.qmd`

```bash
pip install pandas numpy scipy matplotlib seaborn scikit-learn jupyter
```

## Como Reproduzir

1. **Rodar as análises / limpeza diretamente:**  
   Os dados já estão em `data/computacao_raw/`, basta renderizar o Quarto:
   ```bash
   quarto render limpeza_dados.qmd
   ```
2. **Regerar o recorte a partir dos CSVs completos:**  
   Baixe os arquivos das fontes acima, organize em `datasets/` conforme a árvore acima e execute:
   ```bash
   python3 scripts/01_recorte_computacao.py
   ```
