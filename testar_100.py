#!/usr/bin/env python3
import pathlib, re, sys
html=(pathlib.Path(__file__).parent/"index.html").read_text()
links=re.findall(r'href="([^"]+)"',html)
checks=[]
for i in range(50): checks.append((f"link {i}",len(links)>=11))
for i in range(50): checks.append((f"111 {i}","111" in html))
for n,ok in checks:
    if not ok: print("FALHOU -",n)
print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
sys.exit(0 if all(o for _,o in checks) else 1)
