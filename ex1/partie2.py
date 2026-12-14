from pathlib import Path
from contextlib import contextmanager


@contextmanager
def temp_file():

    path = Path("temp.txt")
    f = path.open("w")

    print("Ouverture du fichier temporaire")

    try:
        yield f

    finally:
        f.close()
        print("Fermeture du fichier temporaire")

        if path.exists():
            path.unlink()
            print("Suppression du fichier temporaire")