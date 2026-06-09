"""
Módulo de Relatórios e Análise Geográfica de Meteoritos.
"""

from collections import defaultdict
from datetime import datetime


def _classificar_continente(lat, lng):
    """Heurística geográfica para classificar latitude/longitude em continente."""
    if lat is None or lng is None:
        return "Desconhecido"
    if lat >= 15 and lat <= 75 and lng >= -170 and lng <= -50:
        return "América do Norte"
    if lat >= -60 and lat <= 15 and lng >= -82 and lng <= -34:
        return "América do Sul"
    if lat >= 35 and lat <= 72 and lng >= -25 and lng <= 65:
        return "Europa"
    if lat >= -35 and lat <= 37 and lng >= -20 and lng <= 55:
        return "África"
    if lat >= 0 and lat <= 80 and lng >= 25 and lng <= 180:
        return "Ásia"
    if lat >= -50 and lat <= -10 and lng >= 110 and lng <= 180:
        return "Oceania"
    if lat < -60:
        return "Antártida"
    return "Oceano/Indeterminado"


def analise_geografica(meteoritos):
    """Exibe distribuição de meteoritos por continente."""
    print("\n" + "═" * 55)
    print("          ANÁLISE GEOGRÁFICA POR CONTINENTE")
    print("═" * 55)

    contagem   = defaultdict(int)
    massa_total = defaultdict(float)

    for m in meteoritos:
        lat = m.get("reclat")
        lng = m.get("reclong")
        continente = _classificar_continente(lat, lng)
        contagem[continente] += 1
        if m.get("mass"):
            massa_total[continente] += m["mass"]

    total = sum(contagem.values())
    print(f"\n{'Continente':<25} {'Qtd':>6} {'%':>7}   {'Massa total (kg)':>18}")
    print("─" * 65)
    for cont in sorted(contagem, key=lambda c: contagem[c], reverse=True):
        pct   = contagem[cont] / total * 100 if total else 0
        massa = massa_total[cont] / 1000  # converter g → kg
        barra = "█" * int(pct / 2)
        print(f"{cont:<25} {contagem[cont]:>6} {pct:>6.1f}%   {massa:>16,.1f} kg  {barra}")

    print("─" * 65)
    print(f"{'TOTAL':<25} {total:>6}")

    # Coordenadas extremas
    com_coord = [m for m in meteoritos if m.get("reclat") and m.get("reclong")]
    if com_coord:
        mais_norte = max(com_coord, key=lambda m: m["reclat"])
        mais_sul   = min(com_coord, key=lambda m: m["reclat"])
        mais_leste = max(com_coord, key=lambda m: m["reclong"])
        mais_oeste = min(com_coord, key=lambda m: m["reclong"])
        print("\n   Extremos geográficos:")
        print(f"     Mais ao Norte : {mais_norte['name']} (lat {mais_norte['reclat']:.2f})")
        print(f"     Mais ao Sul   : {mais_sul['name']} (lat {mais_sul['reclat']:.2f})")
        print(f"     Mais a Leste  : {mais_leste['name']} (lng {mais_leste['reclong']:.2f})")
        print(f"     Mais a Oeste  : {mais_oeste['name']} (lng {mais_oeste['reclong']:.2f})")


def relatorio_completo(meteoritos):
    """Gera e imprime um relatório estatístico completo."""
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    print("\n" + "═" * 60)
    print("              RELATÓRIO COMPLETO DO SISTEMA")
    print(f"              Gerado em: {agora}")
    print("═" * 60)

    total = len(meteoritos)
    com_massa = [m for m in meteoritos if m.get("mass")]
    com_ano   = [m for m in meteoritos if m.get("year")]

    print(f"\n  Total de meteoritos  : {total:,}")
    print(f"  Com massa registrada : {len(com_massa):,} ({len(com_massa)/total*100:.1f}%)")
    print(f"  Com ano registrado   : {len(com_ano):,} ({len(com_ano)/total*100:.1f}%)")

    if com_massa:
        massas    = [m["mass"] for m in com_massa]
        media     = sum(massas) / len(massas)
        maior     = max(com_massa, key=lambda m: m["mass"])
        menor     = min(com_massa, key=lambda m: m["mass"] if m["mass"] > 0 else float('inf'))

        print(f"\n  ─── Estatísticas de Massa ───")
        print(f"  Massa total          : {sum(massas)/1_000_000:,.2f} toneladas")
        print(f"  Massa média          : {media:,.2f} g")
        print(f"  Maior meteorito      : {maior['name']} — {maior['mass']:,.1f} g")
        print(f"  Menor meteorito      : {menor['name']} — {menor['mass']:.4f} g")

    if com_ano:
        anos = [m["year"] for m in com_ano]
        print(f"\n  ─── Distribuição Temporal ───")
        print(f"  Registro mais antigo : {min(anos)}")
        print(f"  Registro mais recente: {max(anos)}")

        # Distribuição por século
        por_seculo = defaultdict(int)
        for a in anos:
            seculo = (a // 100) * 100
            por_seculo[seculo] += 1
        print(f"\n  Por século:")
        for s in sorted(por_seculo):
            print(f"    {s}s: {por_seculo[s]:>4} meteoritos")

    # Classes
    classes = defaultdict(int)
    for m in meteoritos:
        classes[m.get("recclass", "?")] += 1
    top_classes = sorted(classes.items(), key=lambda x: x[1], reverse=True)[:10]
    print(f"\n  ─── Top 10 Classes de Meteoritos ───")
    for cls, cnt in top_classes:
        print(f"    {cls:<20} {cnt:>5} ocorrências")

    # Fell vs Found
    fell  = sum(1 for m in meteoritos if m.get("fall","").lower() == "fell")
    found = sum(1 for m in meteoritos if m.get("fall","").lower() == "found")
    print(f"\n  ─── Queda vs Encontrado ───")
    print(f"  Witnessed (Fell)  : {fell:,}")
    print(f"  Found             : {found:,}")

    print("\n" + "═" * 60)

    # Salvar relatório em arquivo
    _salvar_relatorio_txt(meteoritos, agora, total, com_massa, com_ano)


def _salvar_relatorio_txt(meteoritos, agora, total, com_massa, com_ano):
    """Salva um resumo do relatório em arquivo de texto."""
    try:
        import os
        os.makedirs("data", exist_ok=True)
        caminho = "data/relatorio.txt"
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(f"RELATÓRIO DE METEORITOS - {agora}\n")
            f.write("=" * 50 + "\n")
            f.write(f"Total de registros : {total}\n")
            f.write(f"Com massa          : {len(com_massa)}\n")
            f.write(f"Com ano            : {len(com_ano)}\n")
            if com_massa:
                massas = [m["mass"] for m in com_massa]
                f.write(f"Massa média (g)    : {sum(massas)/len(massas):.2f}\n")
                maior = max(com_massa, key=lambda m: m["mass"])
                f.write(f"Maior meteorito    : {maior['name']} ({maior['mass']:.1f} g)\n")
        print(f"\nRelatório salvo em: {caminho}")
    except Exception as e:
        print(f" Não foi possível salvar relatório: {e}")
