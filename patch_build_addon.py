"""Apply the cmake -E env change to an installed build_addon.cmake (8.5.0 or main).

Usage: python patch_build_addon.py <path to etc/cmake/build_addon.cmake>
"""
import re
import sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()
if "set(env_command" in s:
    sys.exit("already patched")
s = s.replace("${_pythonpath} ${CMAKE_COMMAND} -E copy", "${CMAKE_COMMAND} -E copy")
s = s.replace("/${G_NAME}:$ENV{PYTHONPATH}", "/${G_NAME}${sep}$ENV{PYTHONPATH}")
counts = []
for pattern in (
    r"(COMMAND\s+)(\$\{_pythonpath\} MODULE_TOPDIR=)",
    r"(COMMAND\s+)(\$\{G_PYTHONPATH\} GISBASE=)",
    r"(COMMAND\s+)(MODULE_TOPDIR=)",
    r"(COMMAND\s+)(VERSION_NUMBER=)",
):
    s, n = re.subn(pattern, r"\1${env_command} \2", s)
    counts.append(n)
s, n = re.subn(r'(\n\s*set\(sep ":"\)\nendif\(\)\n)', r"\1\nset(env_command ${CMAKE_COMMAND} -E env)\n", s, count=1)
counts.append(n)
old = """PROGRAMS ${OUTDIR}/${GRASSAddon_ScriptDIR}/${G_NAME}.bat"""
bat = """file(WRITE ${OUTDIR}/${GRASSAddon_ScriptDIR}/${G_NAME}.bat
           "@echo off\\n\\"%GRASS_PYTHON%\\" \\"%~dp0${G_NAME}.py\\" %*\\n")
      install("""
s, n = re.subn(r"install\(\s*(?=PROGRAMS \$\{OUTDIR\}/\$\{GRASSAddon_ScriptDIR\}/\$\{G_NAME\}\.bat)", lambda m: bat + "\n        ", s, count=1)
counts.append(n)
block = (
    "  if(NOT TARGET LIBM)\n"
    "    # The C runtime has the math functions (e.g., on Windows).\n"
    "    add_library(LIBM INTERFACE IMPORTED GLOBAL)\n"
    "  endif()\n"
)
s, n = re.subn(r"(macro\(find_M\)\n(?:.*\n)*?)(endmacro\(\))", lambda m: m.group(1) + block + m.group(2), s, count=1)
counts.append(n)
# conda hard-links package files between environments and its cache:
# write a new file and replace, so that only this environment changes
import os

tmp = path + ".new"
open(tmp, "w", encoding="utf-8").write(s)
os.replace(tmp, path)
print("replacements:", counts)
