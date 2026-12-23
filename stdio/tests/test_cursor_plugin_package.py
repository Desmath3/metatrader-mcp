import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_cursor_plugin_manifest_is_valid_and_portable():
    plugin = json.loads((ROOT / ".cursor-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert re.fullmatch(r"[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?", plugin["name"])
    assert plugin["name"] == "tickwire-metatrader"
    assert plugin["displayName"] == "Tickwire for MetaTrader"
    assert plugin["version"] == "1.0.2"
    assert plugin["author"]["name"] == "Tickwire"
    assert plugin["license"] == "MIT"
    assert plugin["category"] == "finance-and-legal"
    assert plugin["homepage"] == "https://tickwire.io/metatrader-mcp-server/"
    assert plugin["repository"] == "https://github.com/Desmath3/metatrader-mcp"
    for field in ("logo", "mcpServers", "skills"):
        assert (ROOT / plugin[field]).exists(), field


def test_cursor_mcp_config_uses_remote_http_without_embedded_credentials():
    config = json.loads((ROOT / "cursor-mcp.json").read_text(encoding="utf-8"))
    server = config["mcpServers"]["tickwire-metatrader"]
    assert server == {
        "type": "http",
        "url": "https://api.tickwire.io/mcp",
    }
    payload = json.dumps(config).lower()
    assert "secret" not in payload
    assert "api_key" not in payload
    assert not re.search(r"twag_[a-z0-9_-]{12,}", payload)


def test_standard_mcp_config_matches_cursor_discovery():
    standard = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
    cursor = json.loads((ROOT / "cursor-mcp.json").read_text(encoding="utf-8"))
    assert standard == cursor


def test_cursor_skill_has_required_frontmatter():
    text = (ROOT / "skills" / "tickwire-metatrader" / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = text.split("---", 2)[1]
    assert re.search(r"^name:\s*tickwire-metatrader\s*$", frontmatter, re.M)
    assert re.search(r"^description:\s*\S", frontmatter, re.M)
