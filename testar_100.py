#!/usr/bin/env python3
"""Prova 100/100 da Central de Demos atualizada para 115 repositórios."""
import pathlib, re, sys

base = pathlib.Path(__file__).parent
html = (base / "index.html").read_text(encoding="utf-8")
readme = (base / "README.md").read_text(encoding="utf-8")
links = re.findall(r'href="([^"]+)"', html)
cards = re.findall(r'<a class="card" href="[^"]+">.*?</a>', html)
checks = []

# Estrutura e contagem (10)
for nome, ok in [
    ("doctype", html.startswith("<!DOCTYPE html>")),
    ("lang pt-BR", 'lang="pt-BR"' in html),
    ("charset", 'charset="utf-8"' in html),
    ("viewport", 'name="viewport"' in html),
    ("titulo", "Central de Demos — Luciano47" in html),
    ("secao 112-115", "Novidades — repositórios 112 a 115" in html),
    ("secao 105-111 mantida", "Repositórios 105 a 111" in html),
    ("rodape 115", "115 repositórios" in html),
    ("sem rodape 111 antigo", "111 repositórios, todos" not in html),
    ("estudantes e MIT", "estudantes e universidades" in html and "MIT" in html),
]:
    checks.append((nome, ok))

# Novidades 112-115: nome, link e prova de cada uma (12)
novidades = [
    ("112 · Morfeu", "https://github.com/Luciano47/servidor-internet", "Teste 1000/1000"),
    ("113 · Escudo Energia", "https://github.com/Luciano47/escudo-energia", "Teste 100/100"),
    ("114 · Escudo Anti-Hacker", "https://github.com/Luciano47/escudo-anti-hacker", "Teste 100/100"),
    ("115 · Guardião dos Programas", "https://github.com/Luciano47/guardiao-programas", "Teste 100/100"),
]
for nome, link, prova in novidades:
    checks.append((f"nome {nome}", nome in html))
    checks.append((f"link {nome}", f'href="{link}"' in html))
    checks.append((f"prova {nome}", prova in html))

# README sincronizado (8)
for trecho in ["112 a 115", "Morfeu", "Escudo Energia", "Escudo Anti-Hacker",
               "Guardião", "115 repositórios", "testar_100.py", "100/100"]:
    checks.append((f"README: {trecho}", trecho in readme))

# Todos os links HTTPS e sem duplicar (2 por link = 46; 22 cards + perfil)
for i, link in enumerate(links):
    checks.append((f"link {i} https", link.startswith("https://")))
    checks.append((f"link {i} unico", links.count(link) == 1))

# Estrutura dos cards novos e total esperado (24)
checks.append(("22 cards", len(cards) == 22))
checks.append(("23 links", len(links) == 23))
for i, card in enumerate(cards):
    checks.append((f"card {i} completo",
                   'class="t"' in card and 'class="d"' in card and 'class="go"' in card))

assert len(checks) == 100, f"esperava 100 verificacoes, achei {len(checks)}"
falhas = [n for n, ok in checks if not ok]
for nome in falhas:
    print("FALHOU -", nome)
print(f"{sum(ok for _, ok in checks)}/100 verificacoes aprovadas")
sys.exit(0 if not falhas else 1)
