def cyber_archives():
    archives = [
        ("lost_archive.txt", "FileNotFoundError"),
        ("classified_vault.txt", "PermissionError"),
        ("standard_archive.txt", "Success")
    ]
    for fichier_nom, scenario in archives:
        try:
            if scenario == "FileNotFoundError":
                raise FileNotFoundError
            elif scenario == "PermissionError":
                raise PermissionError
            else:
                print(f"ROUTINE ACCESS: Attempting access to '{fichier_nom}'...")
                print("SUCCESS: Archive recovered - ``Knowledge preserved for humanity''")
                print("STATUS: Normal operations resumed\n")
                continue

        except FileNotFoundError:
            print(f"CRISIS ALERT: Attempting access to '{fichier_nom}'...")
            print("RESPONSE: Archive not found in storage matrix")
            print("STATUS: Crisis handled, system stable\n")
        except PermissionError:
            print(f"CRISIS ALERT: Attempting access to '{fichier_nom}'...")
            print("RESPONSE: Security protocols deny access")
            print("STATUS: Crisis handled, security maintained\n")

    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    cyber_archives()