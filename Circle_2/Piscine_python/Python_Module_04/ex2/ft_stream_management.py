import sys

def  cyber_archives():
    try:    
        id = input("Input Stream active. Enter archivist ID: ")
        status = input("Input Stream active. Enter status report: ")
        if id == "" or status == "":
            raise ValueError("Invalid input: ID and status report cannot be empty.")
        print(f"\n[STANDARD] Archive status from {id}: {status}", file=sys.stdout)
        print("[ALERT] System diagnostic: Communication channels verified", file=sys.stderr)
        print("[STANDARD] Data transmission complete", file=sys.stdout)

    except ValueError as e:
        print(f"\nERROR: Storage vault not found. Run data generator first. {e}", file=sys.stderr)
    finally:
        print("\nThree-channel communication test successful.", file=sys.stdout)


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n", file=sys.stdout)
    cyber_archives()
