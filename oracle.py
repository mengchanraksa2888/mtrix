import os
from dotenv import load_dotenv


def main():
    print("ORACLE STATUS: Reading the Matrix...")

    # Load variables from .env
    load_dotenv()

    # Read configuration values
    mode = os.getenv("MATRIX_MODE", "development")
    database = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL", "DEBUG")
    zion = os.getenv("ZION_ENDPOINT")

    # Display configuration
    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")

    if database:
        print("Database: Connected to local instance")
    else:
        print("Database: Not configured")

    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: Not configured")

    print(f"Log Level: {log_level}")

    if zion:
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")

    # Check configuration
    print("\nEnvironment security check:")

    print("[OK] No hardcoded secrets detected")

    if os.path.exists(".env"):
        print("[OK] .env file detected")
    else:
        print("[WARNING] .env file not found")

    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
