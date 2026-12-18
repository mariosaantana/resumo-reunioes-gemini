#!/usr/bin/env python3
"""Monta o prompt final da tarefa agendada a partir do config.env.

Uso:
    python scripts/montar_prompt.py                 # lê config.env
    python scripts/montar_prompt.py outro.env       # lê outro arquivo

Gera prompt.final.md na raiz do repositório. Copie o conteúdo dele
para a tarefa agendada no Claude. Sem dependências externas.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MODELO = RAIZ / "prompt" / "resumo-reunioes.md"
SAIDA = RAIZ / "prompt.final.md"


def ler_env(caminho: Path) -> dict:
    valores = {}
    for n, linha in enumerate(caminho.read_text(encoding="utf-8").splitlines(), 1):
        linha = linha.strip()
        if not linha or linha.startswith("#"):
            continue
        if "=" not in linha:
            sys.exit(f"{caminho.name}:{n}: linha sem '=': {linha}")
        chave, valor = linha.split("=", 1)
        valor = valor.strip()
        if valor.startswith('"'):
            # valor entre aspas: vai até a última aspa não escapada
            m = re.match(r'"((?:[^"\\]|\\.)*)"', valor)
            if not m:
                sys.exit(f"{caminho.name}:{n}: aspas não fechadas")
            valor = m.group(1).replace('\\"', '"')
        else:
            valor = valor.split("#", 1)[0].strip()
        valores[chave.strip()] = valor
    return valores


def main() -> None:
    env = RAIZ / (sys.argv[1] if len(sys.argv) > 1 else "config.env")
    if not env.exists():
        sys.exit(f"Não achei {env.name}. Copie config.example.env para config.env e preencha.")
    valores = ler_env(env)
    texto = MODELO.read_text(encoding="utf-8")

    faltando = sorted(set(re.findall(r"\{\{(\w+)\}\}", texto)) - set(valores))
    if faltando:
        sys.exit("Faltam no config: " + ", ".join(faltando))

    texto = re.sub(r"\{\{(\w+)\}\}", lambda m: valores[m.group(1)], texto)

    avisos = [k for k, v in valores.items() if v in ("", "000000000", "Label_X") or "suaempresa" in v]
    SAIDA.write_text(texto, encoding="utf-8")
    print(f"OK: {SAIDA.name} gerado ({len(texto)} caracteres).")
    if avisos:
        print("Atenção, parecem ainda estar com valor de exemplo: " + ", ".join(avisos))


if __name__ == "__main__":
    main()
