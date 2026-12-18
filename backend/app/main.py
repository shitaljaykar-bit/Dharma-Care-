from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .db import tx, init_db, now

STALE_AFTER = 30 * 60  # seconds; same 30-minute rule as the frontend prototype

class CheckIn(BaseModel):
    guest_ref: str = Field(min_length=1, max_length=30)  # a reference, not an ID number
    bed_id: int | None = None  # omit to take the first free bed

def create_app(db_path: str = "dharamcare.db") -> FastAPI:
    app = FastAPI(title="DharamCare API (prototype, no authentication)")
    init_db(db_path)

    def audit(c, action, entity, entity_id):
        c.execute("INSERT INTO audit_log(action,entity,entity_id,at) VALUES(?,?,?,?)",
                  (action, entity, entity_id, now()))

    def facilities(c, fid=None):
        rows = c.execute("""SELECT f.id, f.name, f.area, f.updated_at,
                COUNT(b.id) AS total, COALESCE(SUM(b.status='free'),0) AS free,
                COALESCE(SUM(b.status IN ('occupied','held')),0) AS in_use
            FROM facilities f LEFT JOIN beds b ON b.facility_id=f.id
            WHERE (? IS NULL OR f.id=?) GROUP BY f.id ORDER BY f.id""", (fid, fid)).fetchall()
        return [{**dict(r), "stale": now() - r["updated_at"] > STALE_AFTER} for r in rows]

    @app.get("/facilities")
    def list_facilities():
        with tx(db_path) as c:
            return facilities(c)

    @app.get("/facilities/{fid}")
    def get_facility(fid: int):
        with tx(db_path) as c:
            rows = facilities(c, fid)
        if not rows:
            raise HTTPException(404, "Facility not found")
        return rows[0]

    @app.post("/facilities/{fid}/stays", status_code=201)
    def check_in(fid: int, body: CheckIn):
        with tx(db_path) as c:
            if not c.execute("SELECT 1 FROM facilities WHERE id=?", (fid,)).fetchone():
                raise HTTPException(404, "Facility not found")
            if body.bed_id is None:
                bed = c.execute("SELECT id FROM beds WHERE facility_id=? AND status='free' "
                                "ORDER BY id LIMIT 1", (fid,)).fetchone()
                if not bed:
                    raise HTTPException(409, "No free bed")
            else:
                bed = c.execute("SELECT id,status FROM beds WHERE id=? AND facility_id=?",
                                (body.bed_id, fid)).fetchone()
                if not bed:
                    raise HTTPException(404, "Bed not found in this facility")
                if bed["status"] not in ("free", "held"):
                    raise HTTPException(409, f"Bed is {bed['status']}")
            sid = c.execute("INSERT INTO stays(bed_id,guest_ref,check_in_at,status) "
                            "VALUES(?,?,?,'active')", (bed["id"], body.guest_ref, now())).lastrowid
            c.execute("UPDATE beds SET status='occupied' WHERE id=?", (bed["id"],))
            c.execute("UPDATE facilities SET updated_at=? WHERE id=?", (now(), fid))
            audit(c, "check_in", "stay", sid)
            return {"stay_id": sid, "bed_id": bed["id"]}

    @app.patch("/stays/{sid}/checkout")
    def check_out(sid: int):
        with tx(db_path) as c:
            s = c.execute("SELECT s.status, s.bed_id, b.facility_id FROM stays s "
                          "JOIN beds b ON b.id=s.bed_id WHERE s.id=?", (sid,)).fetchone()
            if not s:
                raise HTTPException(404, "Stay not found")
            if s["status"] != "active":
                raise HTTPException(409, "Stay is already closed")
            c.execute("UPDATE stays SET status='closed', check_out_at=? WHERE id=?", (now(), sid))
            c.execute("UPDATE beds SET status='free' WHERE id=?", (s["bed_id"],))
            c.execute("UPDATE facilities SET updated_at=? WHERE id=?", (now(), s["facility_id"]))
            audit(c, "check_out", "stay", sid)
            return {"stay_id": sid, "bed_id": s["bed_id"]}

    @app.get("/admin/overview")
    def overview():
        with tx(db_path) as c:
            f = facilities(c)
        return {"facilities": f, "total_beds": sum(x["total"] for x in f),
                "free_beds": sum(x["free"] for x in f),
                "stale_facilities": [x["name"] for x in f if x["stale"]]}

    return app

app = create_app()
