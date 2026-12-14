import csv
from datetime import datetime


class BatchProcessor:

    def __init__(self, fichier_csv):
        self.fichier_csv = fichier_csv
        self.fichier = None
        self.journal = None

    def __enter__(self):
        try:
            # Ouverture du fichier CSV
            self.fichier = open(
                self.fichier_csv, "r", encoding="utf-8", newline=""
            )

            # Ouverture du fichier journal
            self.journal = open(
                "journal.log", "a", encoding="utf-8"
            )

            self.journal.write(
                f"\n[{datetime.now()}] Début du traitement\n"
            )

            self.reader = csv.reader(self.fichier)

            # Ignorer l'en-tête
            next(self.reader, None)

            print("Fichiers ouverts avec succès.")

            return self

        except (OSError, csv.Error) as e:
            print("Erreur lors de l'ouverture :", e)
            self.__exit__(None, None, None)
            raise

    def traiter(self):

        try:
            for ligne in self.reader:

                if not ligne:
                    continue

                operation = ligne[0]

                print("Traitement :", operation)

                self.journal.write(
                    f"[{datetime.now()}] Opération : {operation}\n"
                )

        except (OSError, csv.Error, UnicodeError) as e:
            print("Erreur durant le traitement :", e)
            raise

    def __exit__(self, exc_type, exc_value, traceback):

        # Fermeture du CSV
        if self.fichier is not None:
            self.fichier.close()

        # Journalisation de la fin
        if self.journal is not None:
            try:
                if exc_type:
                    self.journal.write(
                        f"[{datetime.now()}] Erreur : {exc_value}\n"
                    )

                self.journal.write(
                    f"[{datetime.now()}] Fin du traitement\n"
                )

                self.journal.close()

            except OSError as e:
                print("Erreur lors de l'écriture du journal :", e)

        print("Fermeture des fichiers terminée.")

        return False