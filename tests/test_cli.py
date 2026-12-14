import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from bd_ai_atlas.cli import load, filter_providers

def test_dataset_loads():
    providers = load()
    assert len(providers) >= 15
    for p in providers:
        assert p["name"] and p["url"].startswith("https://") and p["models"]

def test_bangla_filter():
    results = filter_providers(load(), bangla=True)
    assert results and all(p["bangla"] is True for p in results)

def test_no_card_filter():
    results = filter_providers(load(), no_card=True)
    assert results and all(p["card_required"] is False for p in results)

def test_search_model():
    results = filter_providers(load(), query="whisper")
    assert any(p["name"] == "Groq" for p in results)
