#!/bin/zsh
cd "${0:A:h}/.." || exit 1
if [[ -x "$HOME/.madeira-usb/bin/python" ]]; then
  "$HOME/.madeira-usb/bin/python" -B madeira.py
elif command -v python3 >/dev/null; then
  python3 -B madeira.py
else
  echo 'Python 3 required. See tools/README.md'
fi
read "?Press Enter to close."
