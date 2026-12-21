import subprocess
import sys
from importlib.metadata import version

import tickwire_mcp
from tickwire_mcp.idempotency import IdempotencyKeys


def test_package_version_and_server_factory_are_public():
    assert tickwire_mcp.__version__ == version("tickwire-mcp")
    assert callable(tickwire_mcp.build_server)
    server = tickwire_mcp.build_server(lambda ctx: None)
    assert server.version == tickwire_mcp.__version__


def test_module_help_runs_without_credentials():
    result = subprocess.run(
        [sys.executable, "-m", "tickwire_mcp", "--help"],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "stdio" in result.stdout
    assert "http" in result.stdout


def test_derived_idempotency_key_is_stable_and_scoped():
    keys = IdempotencyKeys(window_s=60)
    args = {"symbol": "EURUSD", "volume": 0.01}
    first, source = keys.key_for("agent-fingerprint", "place_order", args, None)
    second, second_source = keys.key_for("agent-fingerprint", "place_order", args, None)
    other, _ = keys.key_for("agent-fingerprint", "place_order", {"symbol": "GBPUSD", "volume": 0.01}, None)
    assert source == second_source == "derived"
    assert first == second
    assert first != other
    assert first.startswith("d-")
