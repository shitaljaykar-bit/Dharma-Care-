import sqlite3
import pytest
from fastapi.testclient import TestClient
from app.main import create_app

@pytest.fixture
def env(tmp_path):
    path = str(tmp_path / "test.db")
    return TestClient(create_app(path)), path

def fac(client, fid=1):
    return client.get(f"/facilities/{fid}").json()

def first_bed(path, fid=1):
    return sqlite3.connect(path).execute(
        "SELECT id FROM beds WHERE facility_id=? ORDER BY id LIMIT 1", (fid,)).fetchone()[0]

def test_new_facility_is_all_free(env):
    client, _ = env
    f = fac(client)
    assert f["free"] == f["total"] == 24

def test_check_in_takes_a_bed(env):
    client, path = env
    bed = first_bed(path)
    r = client.post("/facilities/1/stays", json={"guest_ref": "G1", "bed_id": bed})
    assert r.status_code == 201
    assert fac(client)["free"] == 23

def test_same_bed_cannot_be_allocated_twice(env):
    client, path = env
    bed = first_bed(path)
    assert client.post("/facilities/1/stays", json={"guest_ref": "G1", "bed_id": bed}).status_code == 201
    assert client.post("/facilities/1/stays", json={"guest_ref": "G2", "bed_id": bed}).status_code == 409
    assert fac(client)["free"] == 23

def test_full_facility_rejects_more_guests(env):
    client, _ = env
    for i in range(16):  # facility 2 has 16 beds
        assert client.post("/facilities/2/stays", json={"guest_ref": f"G{i}"}).status_code == 201
    assert client.post("/facilities/2/stays", json={"guest_ref": "late"}).status_code == 409
    assert fac(client, 2)["free"] == 0

def test_check_out_frees_bed_once(env):
    client, _ = env
    sid = client.post("/facilities/1/stays", json={"guest_ref": "G1"}).json()["stay_id"]
    assert client.patch(f"/stays/{sid}/checkout").status_code == 200
    assert fac(client)["free"] == 24
    assert client.patch(f"/stays/{sid}/checkout").status_code == 409

def test_unknown_ids_return_404(env):
    client, _ = env
    assert client.patch("/stays/999/checkout").status_code == 404
    assert client.get("/facilities/99").status_code == 404

def test_database_itself_blocks_two_active_stays(env):
    _, path = env
    bed = first_bed(path)
    db = sqlite3.connect(path)
    db.execute("INSERT INTO stays(bed_id,guest_ref,check_in_at,status) VALUES(?,?,?,'active')", (bed, "A", 1))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO stays(bed_id,guest_ref,check_in_at,status) VALUES(?,?,?,'active')", (bed, "B", 2))

def test_actions_are_audited(env):
    client, _ = env
    sid = client.post("/facilities/1/stays", json={"guest_ref": "G1"}).json()["stay_id"]
    client.patch(f"/stays/{sid}/checkout")
    _, path = env
    actions = [r[0] for r in sqlite3.connect(path).execute("SELECT action FROM audit_log ORDER BY id")]
    assert actions == ["check_in", "check_out"]
