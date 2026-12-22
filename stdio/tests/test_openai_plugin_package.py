import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def test_openai_plugin_manifest_is_submission_ready_shape():
    plugin = load("plugin.json")
    assert plugin["name"] == "tickwire-metatrader"
    assert plugin["schema" if "schema" in plugin else "$schema"].endswith("plugin.schema.json")
    openai = plugin["extensions"]["com.openai"]
    assert "apps" not in openai
    assert "hooks" not in openai
    interface = openai["interface"]
    for field in ("displayName", "shortDescription", "longDescription", "developerName", "category",
                  "capabilities", "websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        assert interface[field], field
    assert len(interface["displayName"]) <= 30
    assert len(interface["shortDescription"]) <= 30
    assert len(interface["longDescription"]) <= 4000
    assert len(interface["defaultPrompt"]) <= 3
    assert all(len(prompt) <= 128 for prompt in interface["defaultPrompt"])
    assert (ROOT / interface["composerIcon"]).is_file()
    assert (ROOT / interface["logo"]).is_file()
    assert (ROOT / openai["onboardingSkill"]).is_file()


def test_onboarding_skill_metadata_stays_portable():
    text = (ROOT / "skills" / "tickwire-metatrader" / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = text.split("---", 2)[1]
    in_metadata = False
    metadata_keys = []
    for line in frontmatter.splitlines():
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        if indent == 0:
            in_metadata = line.startswith("metadata:")
            continue
        if in_metadata:
            assert indent == 2, f"nested Agent Skills metadata is not portable: {line}"
            key, sep, value = line.strip().partition(":")
            assert sep and value.strip(), f"metadata value must be a string: {line}"
            metadata_keys.append(key)
    assert "homepage" in metadata_keys


def test_openai_review_cases_have_required_shape_and_no_credentials():
    review = load("plugin.json")["extensions"]["com.openai"]["review"]
    cases = review["test_cases"]
    assert len(cases["positive"]) == 5
    assert len(cases["negative"]) == 3
    for case in cases["positive"]:
        assert case["description"]
        assert case["prompt"]
        assert case["tools_triggered"]
        assert case["expected_behavior"]
    for case in cases["negative"]:
        assert case["description"]
        assert case["prompt"]
    raw = json.dumps(review)
    assert "test_credentials" not in raw
    assert "reviewer_instructions" not in raw
    assert not re.search(r"twag_[A-Za-z0-9_-]{12,}", raw)


def test_openai_mcp_auth_uses_public_oauth_not_fixed_keys():
    mcp = load("mcp.json")
    server = mcp["mcpServers"]["tickwire-metatrader"]
    assert server["type"] == "streamable-http"
    assert server["url"] == "https://api.tickwire.io/mcp"
    auth = server["extensions"]["com.openai"]["auth"]
    assert auth["type"] == "oauth"
    assert auth["client"] == {"mode": "dcr"}
    for field in ("authorizationUrl", "tokenUrl", "registrationUrl", "resource"):
        assert auth[field].startswith("https://"), field
        assert "@" not in auth[field]
        assert "#" not in auth[field]
    assert auth["baseScopes"] == ["tickwire.read", "tickwire.trade"]
    assert "secret" not in json.dumps(auth).lower()
    assert "api_key" not in json.dumps(auth)


def test_openai_plugin_zip_has_clean_root_and_no_secret_material(tmp_path):
    output = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_openai_plugin_zip.py"), str(tmp_path)],
        check=True, text=True, capture_output=True,
    ).stdout.strip()
    with zipfile.ZipFile(output) as zf:
        names = sorted(zf.namelist())
        assert names == sorted([
            "LICENSE",
            "assets/tickwire-icon.svg",
            "mcp.json",
            "plugin.json",
            "skills/tickwire-metatrader/SKILL.md",
        ])
        payload = b"\n".join(zf.read(name) for name in names).decode("utf-8", "replace")
        assert not re.search(r"twag_[A-Za-z0-9_-]{12,}", payload)
        assert "test_credentials" not in payload
        assert "reviewer_instructions" not in payload
