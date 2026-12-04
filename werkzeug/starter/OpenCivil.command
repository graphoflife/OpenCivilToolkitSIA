#!/bin/sh
# OpenCivilToolkitSIA für macOS: ein Doppelklick im Finder startet das Programm,
# in einem Terminal, das zeigt, was es meldet. Beim ersten Mal nimmt es dem
# Ordner die Quarantäne, mit der macOS alles Geladene markiert: sonst prüfte
# macOS jede Bibliothek des Python einzeln und hielte jede an.
hier=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P) || exit 1
if xattr -p com.apple.quarantine "$hier/start.py" >/dev/null 2>&1; then
  xattr -dr com.apple.quarantine "$hier" 2>/dev/null
fi
exec "$hier/OpenCivil" "$@"
