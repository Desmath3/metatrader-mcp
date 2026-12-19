import json
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def test_package_version_matches_registry_package_version():
    pyproject = tomllib.loads((ROOT / "stdio" / "pyproject.toml").read_text())
    package_version = pyproject["project"]["version"]

    init_text = (ROOT / "stdio" / "tickwire_mcp" / "__init__.py").read_text()
    assert f'__version__ = "{package_version}"' in init_text

    registry = json.loads((ROOT / "server.json").read_text())
    packages = registry.get("packages", [])
    assert packages, "server.json should advertise the stdio package"
    assert packages[0]["identifier"] == pyproject["project"]["name"]
    assert packages[0]["version"] == package_version
