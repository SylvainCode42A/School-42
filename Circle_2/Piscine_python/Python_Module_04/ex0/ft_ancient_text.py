def recovered_data():
    try:
        fichier = open("ancient_fragment.txt", "r")
        print("Accessing Storage Vault: ancient_fragment.txt")
        print("Connection established...\n")
        print("RECOVERED DATA:")
        for line in fichier:
            print(line.strip())

        fichier.close()

    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first.")
    finally:
        print("\nData recovery complete. Storage unit disconnected.")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    recovered_data()
