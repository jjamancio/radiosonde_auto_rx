#!/usr/bin/env python3
"""
Aplica a correção do logon APRS-IS no auto_rx (inclui a versão no campo "vers").

Uso: python3 apply_aprs_patch.py caminho/para/auto_rx/autorx/aprs.py

Saída:
  0 -> correção aplicada, ou upstream já contém a correção (nada a fazer)
  1 -> não foi possível aplicar (upstream mudou o código) -> pipeline deve falhar
"""
import re
import sys

path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    src = f.read()

# 1) Upstream já corrigiu? Então não há nada a fazer.
# Aceita qualquer nome de software no campo "vers" (ex.: "VK5QI-AutoRX %s" ou,
# a partir da v1.9.1, "radiosonde_auto_rx %s").
if re.search(r'_logon = "user %s pass %s vers \S+ %s\\r\\n"', src):
    print("OK: upstream já envia a versão no logon APRS - nenhuma alteração necessária.")
    sys.exit(0)

# 2) A variável auto_rx_version precisa existir no módulo.
if "auto_rx_version" not in src:
    print("ERRO: 'auto_rx_version' não encontrado em aprs.py - upstream mudou os imports.")
    sys.exit(1)

# 3) Localiza o bloco original do _logon (tolerante a indentação e número de linha).
pattern = re.compile(
    r'(?P<i1>[ \t]*)_logon = "user %s pass %s vers VK5QI-AutoRX\\r\\n" % \([ \t]*\n'
    r'(?P<i2>[ \t]*)self\.aprs_callsign,[ \t]*\n'
    r'[ \t]*self\.aprs_passcode,[ \t]*\n'
    r'(?P<i3>[ \t]*)\)'
)

matches = pattern.findall(src)
if len(matches) != 1:
    print(f"ERRO: esperado 1 bloco _logon, encontrado {len(matches)} - upstream mudou o código.")
    sys.exit(1)


def repl(m):
    i1, i2, i3 = m.group("i1"), m.group("i2"), m.group("i3")
    return (
        f'{i1}_logon = "user %s pass %s vers VK5QI-AutoRX %s\\r\\n" % (\n'
        f"{i2}self.aprs_callsign,\n"
        f"{i2}self.aprs_passcode,\n"
        f"{i2}auto_rx_version,\n"
        f"{i3})"
    )


src = pattern.sub(repl, src)
with open(path, "w", encoding="utf-8") as f:
    f.write(src)

print("OK: correção APRS aplicada em", path)
