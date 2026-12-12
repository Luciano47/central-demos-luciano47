#!/usr/bin/env python3
"""Prova da Central de Demos: 11 demos, sem duplicar, todas https do Luciano47."""
import re, pathlib, sys
html = pathlib.Path(__file__).with_name("index.html").read_text(encoding="utf-8")
links = re.findall(r'href="(https://luciano47\.github\.io/[^"]+)"', html)
esperadas = {
 "jogo-carnaval","planilha-controle-bancario","ninhas-doces-salgados-",
 "suite-seguranca-luciano47","fortaleza-criptografia",
 "protecao-seguranca-banco-de-dados","seguran-a-PHP",
 "calculadora-buraco-negro","meu-blog--java-js",
 "exercicosde-htmls.css-exercio-1","ghazwah.github.io"}
achadas = {u.rstrip("/").rsplit("/",1)[-1] for u in links}
testes = [
 ("11 demos ligadas", len(links)==11),
 ("sem link duplicado", len(set(links))==len(links)),
 ("todas as demos esperadas presentes", achadas==esperadas),
 ("viewport p/ celular (Android/iOS)", 'name="viewport"' in html),
 ("secao estudantes e universidades", "estudantes e universidades" in html),
 ("licenca MIT citada", "MIT" in html),
]
ok = 0
for nome, passou in testes:
    print(("✅" if passou else "❌"), nome); ok += passou
print(f"\n{ok}/{len(testes)} aprovadas")
sys.exit(0 if ok==len(testes) else 1)
