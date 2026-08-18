import sys

def vault_security_system():
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols")
    try:
        print("\nSECURE EXTRACTION:")
        with open("classified_data.txt", "r") as fichier:
            for line in fichier:
                print(line.strip())
    except FileNotFoundError:
        print("[ERROR] Vault data not found!", file=sys.stderr)
    
    print("\nSECURE PRESERVATION:")
    with open("classified_data.txt", "a") as fichier:
        fichier.write("\n[CLASSIFIED] New security protocols archived\n")
        print("[CLASSIFIED] New security protocols archived.")
    print("\nVault automatically sealed upon completion")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    vault_security_system()
