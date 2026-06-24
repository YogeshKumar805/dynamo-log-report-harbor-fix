import json
from pathlib import Path

def load():
    return json.loads(Path('/app/report.json').read_text())

def test_sc1_exists():
    assert Path('/app/report.json').exists()

def test_sc2_total_requests():
    assert load()['total_requests'] == 6

def test_sc3_unique_ips():
    assert load()['unique_ips'] == 3

def test_sc4_top_path():
    assert load()['top_path'] == '/index.html'
