"""Apply the addon build fixes proposed for GRASS to an installed 8.5.0.

Usage: python patch_build_addon.py <path to etc/cmake/build_addon.cmake>

The same changes are on the branch cmake-addon-docs-env for GRASS main.
"""

import os
import re
import sys

ENV_SETUP = """
set(env_command ${CMAKE_COMMAND} -E env)
set(env_pythonpath "$ENV{PYTHONPATH}")
if(WIN32)
  set(path_sep "$<SEMICOLON>")
  string(REPLACE ";" "${path_sep}" env_pythonpath "${env_pythonpath}")
else()
  set(path_sep ":")
endif()
"""

BAT = """file(WRITE ${OUTDIR}/${GRASSAddon_ScriptDIR}/${G_NAME}.bat
           "@echo off\\n\\"%GRASS_PYTHON%\\" \\"%~dp0${G_NAME}.py\\" %*\\n")
      install(
        """

LIBM = """  if(NOT TARGET LIBM)
    # The C runtime has the math functions (e.g., on Windows).
    add_library(LIBM INTERFACE IMPORTED GLOBAL)
  endif()
"""

path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    s = f.read()
if "set(env_command" in s:
    sys.exit("already patched")

counts = {}
# copies need no PYTHONPATH
s = s.replace("${_pythonpath} ${CMAKE_COMMAND} -E copy", "${CMAKE_COMMAND} -E copy")
old = "/${G_NAME}:$ENV{PYTHONPATH}"
counts["pythonpath"] = s.count(old)
s = s.replace(old, "/${G_NAME}${path_sep}${env_pythonpath}")
# VARIABLE=value in front of a command works only in a POSIX shell
for key, pattern in (
    ("env1", r"(COMMAND\s+)(\$\{_pythonpath\} MODULE_TOPDIR=)"),
    ("env2", r"(COMMAND\s+)(\$\{G_PYTHONPATH\} GISBASE=)"),
    ("env3", r"(COMMAND\s+)(MODULE_TOPDIR=)"),
    ("env4", r"(COMMAND\s+)(VERSION_NUMBER=)"),
):
    s, counts[key] = re.subn(pattern, r"\1${env_command} \2", s)
s, counts["setup"] = re.subn(
    r'(\n\s*set\(sep ":"\)\nendif\(\)\n)', lambda m: m.group(1) + ENV_SETUP, s, count=1
)
# the batch file of a script addon was installed but never created
s, counts["bat"] = re.subn(
    r"install\(\s*(?=PROGRAMS \$\{OUTDIR\}/\$\{GRASSAddon_ScriptDIR\}/\$\{G_NAME\}\.bat)",
    lambda m: BAT,
    s,
    count=1,
)
# LIBM was defined only on Unix
s, counts["libm"] = re.subn(
    r"(macro\(find_M\)\n(?:.*\n)*?)(endmacro\(\))",
    lambda m: m.group(1) + LIBM + m.group(2),
    s,
    count=1,
)

# conda hard-links package files between environments and its cache: write a
# new file and replace, so that only this environment changes
tmp = path + ".new"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(s)
os.replace(tmp, path)
print("replacements:", counts)
