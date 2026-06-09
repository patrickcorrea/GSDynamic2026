"""
Módulo de carregamento e manipulação de dados da NASA.
Fonte: NASA Open Data - Meteorite Landings
API: https://data.nasa.gov/resource/gh4g-9sfh.json
"""

import json
import os
import csv
from datetime import datetime

try:
    import urllib.request as urllib_req
except ImportError:
    urllib_req = None

ARQUIVO_CSV   = "data/meteoritos.csv"
ARQUIVO_JSON  = "data/meteoritos.json"
API_URL       = "https://data.nasa.gov/resource/gh4g-9sfh.json?$limit=5000"

CAMPOS = ["id", "name", "nametype", "recclass", "mass", "fall", "year", "reclat", "reclong"]


def carregar_dados():
    """
    Tenta carregar dados na seguinte ordem de prioridade:
    1. Arquivo JSON local (cache)
    2. API da NASA (online)
    3. Arquivo CSV local (fallback)
    Retorna lista de dicionários.
    """
    os.makedirs("data", exist_ok=True)

    # 1. Tenta cache JSON
    if os.path.exists(ARQUIVO_JSON):
        print("Carregando do cache local (JSON)...")
        try:
            dados = _carregar_json()
            if dados:
                print(f"{len(dados)} registros carregados do cache.")
                return dados
        except Exception as e:
            print(f"Erro no cache: {e}")

    # 2. Tenta API NASA
    print("Tentando conectar à API da NASA...")
    try:
        dados = _carregar_api()
        if dados:
            _salvar_json(dados)
            _salvar_csv(dados)
            return dados
    except Exception as e:
        print(f"API indisponível: {e}")

    # 3. Fallback CSV
    if os.path.exists(ARQUIVO_CSV):
        print("Usando arquivo CSV local como fallback...")
        try:
            return _carregar_csv()
        except Exception as e:
            print(f"Erro ao carregar CSV: {e}")

    print("Nenhuma fonte de dados disponível.")
    return []


def _carregar_api():
    """Baixa dados da API da NASA e retorna lista de dicts."""
    with urllib_req.urlopen(API_URL, timeout=10) as resp:
        raw = resp.read().decode("utf-8")
    registros_brutos = json.loads(raw)
    return [_normalizar(r) for r in registros_brutos]


def _normalizar(registro):
    """Normaliza um registro da API para campos padronizados."""
    try:
        mass = float(registro.get("mass", 0) or 0)
    except (ValueError, TypeError):
        mass = None

    try:
        year_raw = registro.get("year", "")
        year = int(year_raw[:4]) if year_raw else None
    except (ValueError, TypeError):
        year = None

    try:
        lat = float(registro.get("reclat", 0) or 0)
    except (ValueError, TypeError):
        lat = None

    try:
        lng = float(registro.get("reclong", 0) or 0)
    except (ValueError, TypeError):
        lng = None

    return {
        "id":       int(registro.get("id", 0)),
        "name":     registro.get("name", "Desconhecido"),
        "nametype": registro.get("nametype", ""),
        "recclass": registro.get("recclass", ""),
        "mass":     mass,
        "fall":     registro.get("fall", ""),
        "year":     year,
        "reclat":   lat,
        "reclong":  lng,
    }


def _salvar_json(dados):
    try:
        with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        print(f"Cache JSON salvo: {ARQUIVO_JSON}")
    except Exception as e:
        print(f"Não foi possível salvar JSON: {e}")


def _carregar_json():
    with open(ARQUIVO_JSON, "r", encoding="utf-8") as f:
        return json.load(f)


def _salvar_csv(dados):
    try:
        with open(ARQUIVO_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writeheader()
            writer.writerows(dados)
        print(f"CSV salvo: {ARQUIVO_CSV}")
    except Exception as e:
        print(f"Não foi possível salvar CSV: {e}")


def _carregar_csv():
    meteoritos = []
    with open(ARQUIVO_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                row["id"]   = int(row.get("id", 0) or 0)
                row["mass"] = float(row["mass"]) if row.get("mass") else None
                row["year"] = int(row["year"])   if row.get("year") else None
                row["reclat"]  = float(row["reclat"])  if row.get("reclat")  else None
                row["reclong"] = float(row["reclong"]) if row.get("reclong") else None
                meteoritos.append(row)
            except Exception:
                continue
    return meteoritos


def exibir_meteorito(m):
    """Exibe os detalhes de um meteorito de forma formatada."""
    print("─" * 50)
    print(f"  Nome     : {m.get('name', '?')}")
    print(f"  ID       : {m.get('id', '?')}")
    print(f"  Classe   : {m.get('recclass', '?')}")
    massa_str = f"{m['mass']:,.2f} g" if m.get('mass') else 'Desconhecida'
    print(f"  Massa    : {massa_str}")
    print(f"  Ano      : {m.get('year', '?')}")
    print(f"  Queda    : {m.get('fall', '?')}")
    lat = m.get('reclat')
    lng = m.get('reclong')
    if lat is not None and lng is not None:
        print(f"  Latitude : {lat:.4f}")
        print(f"  Longitude: {lng:.4f}")
    print("─" * 50)
