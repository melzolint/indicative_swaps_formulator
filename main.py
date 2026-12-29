"""Application entry point. Currently performs scaffold initialization only."""
from src.config import PROJECT_ROOT, ensure_directories

def main() -> None:
    ensure_directories()
    print(f"Project root: {PROJECT_ROOT}")
    print("Project directories initialized successfully.")
    print("Swap formulation is not implemented yet.")

if __name__ == "__main__":
    main()
