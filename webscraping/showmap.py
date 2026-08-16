# Launches a map in the browser using an address from the command line or clipboard
import sys
import webbrowser

import pyperclip

if len(sys.argv) > 1:
    address = " ".join(sys.argv[1:])
else:
    address = pyperclip.paste()

webbrowser.open("https://www.openstreetmap.org/search?query=" + address)
