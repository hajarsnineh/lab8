from contextlib import ExitStack


def gerer_fichiers():

    paths = ["a.txt", "b.txt", "c.txt"]

    with ExitStack() as stack:

        files = [
            stack.enter_context(open(p, "w", encoding="utf-8"))
            for p in paths
        ]

        for f in files:
            f.write("Test de gestion des fichiers\n")

        print("Tous les fichiers ont été écrits.")

    print("Tous les fichiers sont fermés.")