"""Puts a border around every table cell of an .odt file, because pandoc writes tables without lines
and the style template cannot change that. Usage: python3 tools/odt.py FILE"""
import os
import sys
import zipfile

source = sys.argv[1]
target = source + ".new"
with zipfile.ZipFile(source) as old, zipfile.ZipFile(target, "w") as new:
    for entry in old.infolist():
        data = old.read(entry)
        if entry.filename == "content.xml":
            text = data.decode("utf-8")
            if "<table:table " in text and 'fo:border="none"' not in text:
                sys.exit("tools/odt.py: pandoc writes other cell styles now, adapt this script")
            data = text.replace('fo:border="none"', 'fo:border="0.5pt solid #94a3b8" fo:padding="0.04in"').encode("utf-8")
        new.writestr(entry, data, zipfile.ZIP_STORED if entry.filename == "mimetype" else zipfile.ZIP_DEFLATED)
os.replace(target, source)
