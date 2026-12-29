"""Initial smoke tests; business-rule tests will be added later."""
from src.config import PROJECT_ROOT, INPUT_DIR, REFERENCE_DIR, OUTPUT_DIR, LOG_DIR, ensure_directories

def test_project_paths():
    assert (PROJECT_ROOT / "main.py").is_file()
    assert INPUT_DIR == PROJECT_ROOT / "data" / "input"
    assert REFERENCE_DIR == PROJECT_ROOT / "data" / "reference"
    assert OUTPUT_DIR == PROJECT_ROOT / "data" / "output"
    assert LOG_DIR == PROJECT_ROOT / "logs"

def test_directories_exist():
    ensure_directories()
    assert all(path.is_dir() for path in (INPUT_DIR, REFERENCE_DIR, OUTPUT_DIR, LOG_DIR))
