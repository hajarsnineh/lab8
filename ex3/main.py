from batch_processor import BatchProcessor


print("===== DÉBUT DU PROGRAMME =====")

try:
    with BatchProcessor("operations.csv") as processor:

        processor.traiter()

except Exception as e:
    print("Une erreur est survenue :", e)

print("===== FIN DU PROGRAMME =====")