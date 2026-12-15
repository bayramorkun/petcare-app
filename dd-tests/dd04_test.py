# DD-04 Test: ein Haustier pro Anfrage oder mehrere?
import sqlite3

con = sqlite3.connect(":memory:")
with open("sql/create_tables.sql", encoding="utf-8") as f:
    con.executescript(f.read())

cols = [r[1] for r in con.execute("PRAGMA table_info(care_requests)")]

con.execute("INSERT INTO users (id, name, email, password_hash, is_owner, active_role) "
            "VALUES (1, 'Test', 'test@example.com', 'x', 1, 'owner')")
con.execute("INSERT INTO pets (id, owner_id, name, species) VALUES (1, 1, 'Bello', 'dog')")
con.execute("INSERT INTO pets (id, owner_id, name, species) VALUES (2, 1, 'Minka', 'cat')")

if "pet_id" in cols:
    print("Getestete Option: A (ein Haustier pro Anfrage)")
    print("Zwei Haustiere im selben Zeitraum = zwei Anfragen")
    con.execute("INSERT INTO care_requests (id, pet_id, start_date, end_date, city) "
                "VALUES (1, 1, '2027-02-20', '2027-02-27', 'Berlin')")
    con.execute("INSERT INTO care_requests (id, pet_id, start_date, end_date, city) "
                "VALUES (2, 2, '2027-02-20', '2027-02-27', 'Berlin')")
else:
    print("Getestete Option: B (mehrere Haustiere pro Anfrage)")
    print("Zwei Haustiere im selben Zeitraum = eine Anfrage")
    con.execute("INSERT INTO care_requests (id, owner_id, start_date, end_date, city) "
                "VALUES (1, 1, '2027-02-20', '2027-02-27', 'Berlin')")
    con.execute("INSERT INTO care_request_pets (request_id, pet_id) VALUES (1, 1)")
    con.execute("INSERT INTO care_request_pets (request_id, pet_id) VALUES (1, 2)")

print()
print("Bestehende Abfrage für offene Anfragen (wie in applications.py):")
try:
    rows = con.execute(
        "SELECT cr.id, cr.city, p.name, p.species FROM care_requests cr "
        "JOIN pets p ON p.id = cr.pet_id "
        "WHERE cr.selected_sitter_id IS NULL ORDER BY cr.id"
    ).fetchall()
    for row in rows:
        print(row)
except sqlite3.OperationalError as e:
    print("Fehler:", e)