from lib.storage import save_data, load_data


def test_save_then_load_returns_same_data(tmp_path):
    path = tmp_path / "test.json"
    save_data({"name": "Maya"}, str(path))
    assert load_data(str(path)) == {"name": "Maya"}

def test_load_missing_file_returns_none(tmp_path):
    assert load_data(str(tmp_path / "missing.json")) is None

#tmp_path is a built-in pytest feature. It gives each test a temporary folder, so the real data/moneywisely.json is never touched.