from contextlib import ExitStack
from datetime import datetime
from connection import ConnectionManager


# Partie 2 : Gestion normale
def gestion_normale():

    print("\n===== PARTIE 2 : GESTION NORMALE =====")

    with ExitStack() as stack:

        log = stack.enter_context(
            open("log.txt", "a", encoding="utf-8")
        )

        conn = stack.enter_context(
            ConnectionManager("Serveur X")
        )

        log.write(
            f"[{datetime.now()}] Tâche effectuée sur {conn.service_name}\n"
        )

        print("Tâche effectuée avec succès.")


# Partie 3 : Simulation d'une erreur
def gestion_erreur():

    print("\n===== PARTIE 3 : SIMULATION D'ERREUR =====")

    try:
        with ExitStack() as stack:

            log = stack.enter_context(
                open("log.txt", "a", encoding="utf-8")
            )

            conn = stack.enter_context(
                ConnectionManager("Base Y")
            )

            log.write(
                f"[{datetime.now()}] Traitement sur {conn.service_name}\n"
            )

            raise RuntimeError("Erreur de traitement")

    except RuntimeError as e:
        print(f"Exception récupérée : {e}")