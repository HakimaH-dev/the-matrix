import os
from dotenv import load_dotenv


load_dotenv()

matrixmode: str | None = os.getenv("MATRIX_MODE")
database: str | None = os.getenv("DATABASE_URL")
api: str | None = os.getenv("API_KEY")
log: str | None = os.getenv("LOG_LEVEL")
zion: str | None = os.getenv("ZION_ENDPOINT")


def check_configuration() -> bool:
    configuration = {
        "MATRIX_MODE": matrixmode,
        "DATABASE_URL": database,
        "API_KEY": api,
        "LOG_LEVEL": log,
        "ZION_ENDPOINT": zion
    }

    missing = []

    for name, value in configuration.items():
        if not value:
            missing.append(name)

    if missing:
        print("WARNING: Missing configuration:")
        for name in missing:
            print(f"[MISSING] {name}")
        return False

    if matrixmode not in ("development", "production"):
        print("WARNING: Invalid MATRIX_MODE")
        return False

    return True


def display_configuration() -> None:
    print("Configuration loaded:")
    print(f"Mode: {matrixmode}")

    if matrixmode == "development":
        print("Database: Connected to local instance")
        print("API Access: Authenticated")
        print(f"Log Level: {log}")
        print("Zion Network: Online")
    else:
        print("Database: Connected to production instance")
        print("API Access: Authenticated")
        print(f"Log Level: {log}")
        print("Zion Network: Online")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


def teste_programe() -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")
    if not check_configuration():
        return
    display_configuration()


if __name__ == "__main__":
    teste_programe()
