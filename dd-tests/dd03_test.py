# DD-03 Test: Verweis auf Haustierprofil (A) oder Kopie der Haustierdaten (B)
# Nutzt die create_tables.sql des aktuellen Branches und eine Datenbank im Arbeitsspeicher.
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("PRAGMA foreign_keys = ON")
with open("sql/create_tables.sql", encoding="utf-8") as f:
    con.executescript(f.read())

con.execute(
    "INSERT INTO users (id, name, email, password_hash, is_owner, is_sitter, active_role) "
    "VALUES (1, 'Testbesitzer', 'test@example.com', 'x', 1, 0, 'owner')"
)

columns = [row[1] for row in con.execute("PRAGMA table_info(care_requests)")]
option_a = "pet_id" in columns
print("Getestete Option:", "A (Verweis über pet_id)" if option_a else "B (Kopie der Haustierdaten)")

zeitraeume = [("2027-02-01", "2027-02-05"), ("2027-03-01", "2027-03-05")]

if option_a:
    con.execute(
        "INSERT INTO pets (id, owner_id, name, species, age_years) VALUES (1, 1, 'Bello', 'dog', 3)"
    )
    for start, end in zeitraeume:
        con.execute(
            "INSERT INTO care_requests (pet_id, start_date, end_date, city) VALUES (1, ?, ?, 'Berlin')",
            (start, end),
        )
    print("Bello wird ein Jahr älter: eine Änderung im Haustierprofil")
    con.execute("UPDATE pets SET age_years = 4 WHERE id = 1")
    rows = con.execute(
        "SELECT care_requests.id, pets.name, pets.age_years "
        "FROM care_requests JOIN pets ON care_requests.pet_id = pets.id"
    )
else:
    for start, end in zeitraeume:
        con.execute(
            "INSERT INTO care_requests (owner_id, pet_name, pet_species, pet_age_years, "
            "start_date, end_date, city) VALUES (1, 'Bello', 'dog', 3, ?, ?, 'Berlin')",
            (start, end),
        )
    print("Bello wird ein Jahr älter: Änderung nur in Anfrage 1")
    con.execute("UPDATE care_requests SET pet_age_years = 4 WHERE id = 1")
    rows = con.execute("SELECT id, pet_name, pet_age_years FROM care_requests")

print("Anfrage | Haustier | Alter")
for row in rows:
    print(row)