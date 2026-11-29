"""Recorta os datasets brutos da UFRN para os cursos de Computação.

Estrutura esperada dos dados brutos (não versionados):
  datasets/matriculas/matriculas-AAAA.P.csv
  datasets/situacoes/situacoes-discentes-AAAA.P[.csv]
  datasets/cursos-de-graduacao.csv
"""

from pathlib import Path
import re
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "datasets"
OUT_DIR = ROOT / "data" / "computacao_raw"

COMPUTACAO_IDS = {
  "92127264",   # Tecnologia da Informação (BTI - Natal)
  "2000013",    # Ciência da Computação (Natal)
  "2000026",    # Engenharia de Computação (Natal)
  "181657650",  # Engenharia de Computação (Caicó)
  "17848940",   # Engenharia de Software (Natal)
  "178733979",  # Bacharelado em Inteligência Artificial (Natal - 2026)
  "185728896",  # Ciência de Dados (Natal - 2026)
}

PERIOD_RE = re.compile(r"-(\d{4})[.\-]([12])(?:\.csv)?$")


def extract_year_period(filename: str) -> tuple[int, int]:
  """Extrai (ano, periodo) de nomes como 'matriculas-2022.1.csv' ou 'situacoes-discentes-2022.1'."""
  match = PERIOD_RE.search(filename)
  if not match:
    raise ValueError(f"Não foi possível extrair ano/período de: {filename}")
  return int(match.group(1)), int(match.group(2))


def require(path: Path) -> Path:
  if not path.exists():
    sys.exit(
      f"Erro: '{path}' não encontrado. Coloque os CSVs brutos do dados.ufrn.br "
      "em 'datasets/' (veja a estrutura no topo deste script)."
    )
  return path


def scope_semestral(folder: str, prefix: str, label: str, out_name: str) -> None:
  """Empilha os arquivos semestrais de `folder` filtrando pelos cursos de Computação."""
  src = require(RAW_DIR / folder)
  files = sorted(p for p in src.iterdir() if p.is_file() and p.name.startswith(prefix))
  if not files:
    sys.exit(f"Erro: nenhum arquivo '{prefix}*' em '{src}'.")

  frames = []
  total_raw = 0
  for path in files:
    ano, periodo = extract_year_period(path.name)
    df = pd.read_csv(path, sep=";", dtype=str, keep_default_na=False)
    total_raw += len(df)
    sub = df[df["id_curso"].isin(COMPUTACAO_IDS)].copy()
    sub["ano_ref"] = ano
    sub["periodo_ref"] = periodo
    frames.append(sub)
    print(f"  {path.name}: {len(df):,} -> {len(sub):,} linhas")

  out = pd.concat(frames, ignore_index=True)
  out_path = OUT_DIR / out_name
  out.to_csv(out_path, sep=";", index=False, compression="gzip")
  size_mb = out_path.stat().st_size / (1024 * 1024)
  print(f"[{label}] Total bruto: {total_raw:,} -> Recorte: {len(out):,} ({size_mb:.2f} MB)\n")


def scope_cursos() -> None:
  cursos = pd.read_csv(
    require(RAW_DIR / "cursos-de-graduacao.csv"), sep=";", dtype=str, keep_default_na=False
  )
  sub = cursos[cursos["id_curso"].isin(COMPUTACAO_IDS)].copy()
  sub.to_csv(OUT_DIR / "cursos_computacao.csv.gz", sep=";", index=False, compression="gzip")
  print(f"[cursos] {len(cursos):,} -> {len(sub):,} cursos")


def main() -> None:
  OUT_DIR.mkdir(parents=True, exist_ok=True)
  print("Gerando recorte bruto (sem limpeza) para cursos de Computação...\n")
  scope_semestral("matriculas", "matriculas-", "matriculas", "matriculas_computacao_raw.csv.gz")
  scope_semestral("situacoes", "situacoes-discentes-", "situacoes", "situacoes_computacao_raw.csv.gz")
  scope_cursos()
  print("\nConcluído! Arquivos salvos em:", OUT_DIR)


if __name__ == "__main__":
  main()
