
def create_new_storage_unit():
    try:
        fichier = open("new_discovery.txt", "w")
        print("Initializing new storage unit: new_discovery.txt")
        print("Storage unit created successfully...\n")
        print("Inscribing preservation data...")
        fichier.write("[ENTRY 001] New quantum algorithm discovered\n")
        fichier.write("[ENTRY 002] Efficiency increased by 347%\n")
        fichier.write("[ENTRY 003] Archived by Data Archivist trainee")
        fichier.close()

        fichier = open("new_discovery.txt", "r")
        for line in fichier:
            print(line.strip())
        fichier.close()
    except FileNotFoundError as e:
        print(f"Error creating storage unit: {e}")
    finally:
        print("\nData inscription complete. Storage unit sealed.")
        print("Archive 'new_discovery.txt' ready for long-term preservation.")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    create_new_storage_unit()
