CREATE TABLE IF NOT EXISTS facilities (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  area TEXT NOT NULL,
  updated_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS beds (
  id INTEGER PRIMARY KEY,
  facility_id INTEGER NOT NULL REFERENCES facilities(id),
  code TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'free'
    CHECK (status IN ('free','occupied','held','repair'))
);
CREATE TABLE IF NOT EXISTS stays (
  id INTEGER PRIMARY KEY,
  bed_id INTEGER NOT NULL REFERENCES beds(id),
  guest_ref TEXT NOT NULL,
  check_in_at INTEGER NOT NULL,
  check_out_at INTEGER,
  status TEXT NOT NULL CHECK (status IN ('active','closed'))
);
-- A bed can have many past stays but only ONE active stay at a time.
CREATE UNIQUE INDEX IF NOT EXISTS one_active_stay ON stays(bed_id) WHERE status = 'active';
CREATE TABLE IF NOT EXISTS audit_log (
  id INTEGER PRIMARY KEY,
  action TEXT NOT NULL,
  entity TEXT NOT NULL,
  entity_id INTEGER NOT NULL,
  at INTEGER NOT NULL
);
