import zipfile

with zipfile.ZipFile("mars_base.zip", "r") as z:
    z.extractall()