# CompAnalytics — Análise de Desempenho e Evasão em Computação (UFRN, 2022–2026)

Projeto final de Ciência de Dados utilizando dados abertos do SIGAA/UFRN, com foco nos 7 cursos de graduação em Computação:
- Tecnologia da Informação (BTI) (`92127264`)
- Ciência da Computação (`2000013`)
- Engenharia de Computação — Natal (`2000026`) e Caicó (`181657650`)
- Engenharia de Software (`17848940`)
- Bacharelado em Inteligência Artificial (`178733979`, ingressantes 2026)
- Ciência de Dados (`185728896`, ingressantes 2026)

O projeto é dividido em **duas frentes complementares**:
- **Frente 1 — Análise Micro (Risco de Reprovação Pós-U1):** acompanha o desempenho imediato após a 1ª unidade para segmentar perfis (K-Means) e estimar o risco de insucesso nas disciplinas do semestre atual (Random Forest + `GroupKFold`).
- **Frente 2 — Análise Macro (Fadiga e Trancamento do Curso):** analisa a trajetória longitudinal acumulada até o semestre *t* para prever a probabilidade de trancamento ou cancelamento nos **próximos 2 semestres** ($t+1$ ou $t+2$).

## Fontes de Dados (`dados.ufrn.br`)

Todos os dados originais são públicos e estão disponíveis no [Portal de Dados Abertos da UFRN (Grupo Ensino)](https://dados.ufrn.br/dataset?groups=ensino):

- **Matrículas em Componentes (`2022.1`–`2026.2`):** https://dados.ufrn.br/dataset/matriculas-componentes
- **Situações de Discentes (`2022.1`–`2026.2`):** https://dados.ufrn.br/dataset/situacoes-de-discentes
- **Cursos de Graduação:** https://dados.ufrn.br/dataset/cursos-de-graduacao

> **Nota sobre os dados:** a pasta `datasets/` não foi incluída no repositório porque os CSVs originais somam ~725 MB e ultrapassam o limite do GitHub. Em seu lugar, `data/computacao_raw/` já traz o recorte bruto dos cursos de Computação (gerado por `scripts/01_recorte_computacao.py`).

## Estrutura do Repositório

```text
.
├── .github/
│   └── workflows/
│       └── publish.yml                     # Publicação automática no GitHub Pages
├── _quarto.yml                             # Configuração e navegação do site Quarto
├── index.qmd                               # Página inicial do site
├── styles.css                              # Tema customizado
├── requirements.txt                        # Dependências Python do projeto
├── README.md
├── quartos/
│   ├── risco/                              # Frente 1 — Análise Micro (Pós-U1)
│   │   ├── 01-limpeza.qmd                  # Auditoria, anti-leakage e bases limpas
│   │   ├── 02-eda.qmd                      # Análise exploratória e seleção das 5 features
│   │   ├── 03-modelagem.qmd                # PCA, UMAP, K-Means, GroupKFold e Random Forest
│   │   └── 04-simulador.qmd                # Simulador de risco pós-U1
│   └── fadiga/                             # Frente 2 — Análise Macro (Evasão/Trancamento)
│       ├── 01-limpeza.qmd                  # Base longitudinal e alvo futuro (t+1 / t+2)
│       ├── 02-exploratoria.qmd             # Descobertas longitudinais e seleção de 8 features
│       ├── 03-modelagem.qmd                # PCA, UMAP, K-Means e Random Forest
│       └── 04-simulador.qmd                # Simulador de risco de trancamento
├── scripts/
│   └── 01_recorte_computacao.py            # Recorta os CSVs brutos de datasets/ para Computação
├── data/
│   ├── computacao_raw/                     # Recorte bruto (sem limpeza) dos cursos de Computação
│   │   ├── cursos_computacao.csv.gz
│   │   ├── matriculas_computacao_raw.csv.gz
│   │   └── situacoes_computacao_raw.csv.gz
│   └── processed/                          # Bases limpas em Parquet geradas pelos relatórios
│       ├── matriculas_limpas.parquet
│       ├── resumo_aluno_semestre.parquet
│       ├── situacoes_limpas.parquet
│       ├── fadiga_base.parquet
│       └── fadiga_modelagem.parquet
├── models/                                 # Pipelines treinados exportados (.joblib)
│   ├── pipeline_risco_u1.joblib
│   └── pipeline_fadiga.joblib
├── _freeze/                                # Cache de execução para build rápido no CI
└── _site/                                  # Site HTML estático gerado pelo Quarto
```

## Desenho Temporal

- **Frente 1 (Risco Pós-U1):**
  - **Treino e Validação Cruzada (`GroupKFold` por `id_discente`):** `2022.1` a `2025.2`.
  - **Teste Cego (*Out-of-Time*):** `2026.1`.
  - **Simulação em andamento:** `2026.2`.
- **Frente 2 (Fadiga e Trancamento):**
  - **Treino:** `2022.1` a `2024.2` (`2025.1` fica fora para não sobrepor o horizonte futuro do teste).
  - **Teste Cego (*Out-of-Time*):** `2025.2` (horizonte futuro em `2026.1–2026.2`).

## Pré-requisitos

- **Python 3.10+**
- **Quarto CLI** (`quarto`) — [instalação oficial](https://quarto.org/docs/get-started/)
- **Bibliotecas Python** listadas em `requirements.txt` (`pandas`, `numpy`, `scipy`, `pyarrow`, `matplotlib`, `seaborn`, `scikit-learn`, `umap-learn`, `lightgbm`, `shap`, `jupyter`, `ipykernel`)

## Como Rodar o Projeto (Passo a Passo)

### 1. Clonar o repositório e criar o ambiente virtual

```bash
git clone https://github.com/GabrielSilva66/CompAnalytics.git
cd CompAnalytics

python3 -m venv .venv
source .venv/bin/activate   # No Windows: .venv\Scripts\activate
```

### 2. Instalar as dependências Python e conferir o Quarto

```bash
pip install -r requirements.txt
quarto --version
```

### 3. (Opcional) Regerar o recorte bruto a partir do SIGAA completo

Os dados recortados já estão prontos em `data/computacao_raw/`. Caso queira regerá-los dos CSVs completos:
1. Baixe os arquivos de matrículas, situações e cursos no `dados.ufrn.br` e organize em `datasets/`.
2. Execute:
   ```bash
   python3 scripts/01_recorte_computacao.py
   ```

### 4. Executar e renderizar os relatórios

- **Renderizar o site completo (recomendado):**
  ```bash
  quarto render
  ```
- **Ou rodar manualmente em ordem de dependência** (necessário caso limpe `data/processed/` e `models/`):
  ```bash
  # Frente 1 — Risco
  quarto render quartos/risco/01-limpeza.qmd
  quarto render quartos/risco/02-eda.qmd
  quarto render quartos/risco/03-modelagem.qmd
  quarto render quartos/risco/04-simulador.qmd

  # Frente 2 — Fadiga (depende de matriculas_limpas e resumo_aluno_semestre da Frente 1)
  quarto render quartos/fadiga/01-limpeza.qmd
  quarto render quartos/fadiga/02-exploratoria.qmd
  quarto render quartos/fadiga/03-modelagem.qmd
  quarto render quartos/fadiga/04-simulador.qmd
  ```

### 5. Visualizar o relatório no navegador

- **Servidor interativo do Quarto (atualiza ao editar):**
  ```bash
  quarto preview
  ```
