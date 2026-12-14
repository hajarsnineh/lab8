from partie1 import TempFileWriter
from partie2 import temp_file
from partie3 import gerer_fichiers


# PARTIE 1
print("\n===== PARTIE 1 =====")

with TempFileWriter() as f:
    f.write("Contenu temporaire\n")
    f.write("Test de la partie 1\n")


# PARTIE 2
print("\n===== PARTIE 2 =====")

with temp_file() as f:
    f.write("Autre test\n")
    f.write("Test de la partie 2\n")


# PARTIE 3
print("\n===== PARTIE 3 =====")

gerer_fichiers()