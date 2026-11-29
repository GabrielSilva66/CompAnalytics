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

> **Por que `datasets/` está no `.gitignore`?**  
> Os CSVs brutos completos de toda a UFRN somam ~725 MB, inviabilizando o envio direto ao GitHub. Para garantir reprodutibilidade sem perder a sujeira original dos dados, o script `scripts/01_recorte_computacao.py` **apenas filtra pelos `id_curso` de Computação** (sem limpar, deduplicar ou padronizar) e salva o recorte bruto em `data/computacao_raw/`.

## Estrutura do Repositório

```text
.
├── .gitignore
├── README.md
├── scripts/
│   └── 01_recorte_computacao.py          # Recorta os CSVs brutos para os cursos de Computação
├── data/
│   └── computacao_raw/                   # Recorte bruto e não limpo (~3,7 MB, versionado no Git)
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
