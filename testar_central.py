#!/usr/bin/env python3
"""Prova: 11 demos + 7 novidades 105-111, sem duplicar, contagem 111."""
import re, pathlib, sys
html = pathlib.Path(__file__).with_name("index.html").read_text(encoding="utf-8")
links = re.findall(r'href="(https://luciano47\.github\.io/[^"]+)"', html)
novidades = re.findall(r'href="(https://github\.com/Luciano47/[^"]+)"', html)
novos = {"detector-senha-vazada","backup-criptografado","monitor-wifi","monitor-corpo-humano","terra-medidas","organizador-abas","cofre-senhas-fortaleza"}
achados = {u.rstrip("/").rsplit("/",1)[-1] for u in novidades}
esperadas = {
 "jogo-carnaval","planilha-controle-bancario","ninhas-doces-salgados-",
 "suite-seguranca-luciano47","fortaleza-criptografia",
 "protecao-seguranca-banco-de-dados","seguran-a-PHP",
 "calculadora-buraco-negro","meu-blog--java-js",
 "exercicosde-htmls.css-exercio-1","ghazwah.github.io"}
achadas = {u.rstrip("/").rsplit("/",1)[-1] for u in links}
testes = [
 ("11 demos ligadas", len(links)==11),
 ("7 novidades 105-111 ligadas", novos <= achados),
 ("contagem 111 e sem 100 antigo", "111 repositórios" in html and "100 repositórios" not in html),
 ("100/100 nas novidades", html.count("100/100")>=7),
 ("sem link duplicado", len(set(links+novidades))==len(links+novidades)),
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
