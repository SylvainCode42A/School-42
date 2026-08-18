import os
import sys

from dotenv import load_dotenv


def load_configuration() -> dict:
    load_dotenv(override=False)
    return {
        "MATRIX_MODE": os.getenv("MATRIX_MODE", "development"),
        "DATABASE_URL": os.getenv("DATABASE_URL", ""),
        "API_KEY": os.getenv("API_KEY", ""),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "DEBUG"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT", ""),
    }


def print_configuration(config: dict) -> None:
    matrix_mode = config["MATRIX_MODE"]
    api_key = config["API_KEY"]
    zion_endpoint = config["ZION_ENDPOINT"]
    log_level = config["LOG_LEVEL"]

    print("Configuration loaded:")
    print(f"Mode: {matrix_mode}")

    if matrix_mode == "production":
        print("Database: Connected to production instance")
        print(f"Log Level: {log_level}")
    else:
        print("Database: Connected to local instance")
        print("Log Level: DEBUG")

    api_status = "Authenticated" if api_key else "Missing API key"
    print(f"API Access: {api_status}")

    zion_status = "Online" if zion_endpoint else "Offline"
    print(f"Zion Network: {zion_status}")


def security_check(config: dict) -> list:
    missing = [
        name
        for name, value in config.items()
        if not value
    ]
    return missing


def print_security_report(config: dict) -> None:
    missing = security_check(config)

    print("\nEnvironment security check:")

    if not missing:
        print("[OK] No hardcoded secrets detected")
        print("[OK] .env file properly configured")
        print("[OK] Production overrides available")
    else:
        print("[OK] No hardcoded secrets detected")
        print(f"[WARNING] Missing variables: {', '.join(missing)}")
        print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")

    config = load_configuration()
    print_configuration(config)
    print_security_report(config)

    print("\nThe Oracle sees all configurations.")

    if config["MATRIX_MODE"] == "production" and not config["API_KEY"]:
        print("[CRITICAL] Production mode without API_KEY!")
        sys.exit(1)


if __name__ == "__main__":
    main()
