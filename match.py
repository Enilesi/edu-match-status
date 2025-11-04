import csv
import unicodedata

def normalize(s):
    if not isinstance(s, str):
        return ""
    s = s.strip().upper()
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")

def main():
    with open('statut.csv', newline='', encoding='utf-8-sig') as f1, open('logistics.csv', newline='', encoding='utf-8-sig') as f2:
        statut_rows = list(csv.reader(f1))
        logistics_rows = list(csv.reader(f2))

    logistics_lookup = {}
    for row in logistics_rows:
        if len(row) >= 3:
            nume = normalize(row[0])
            prenume = normalize(row[1])
            phone = row[2].strip()
            if nume and prenume and phone:
                logistics_lookup[(nume, prenume)] = phone

    matches = []
    for row in statut_rows[1:]:
        if len(row) >= 5:
            departament = normalize(row[2])
            statut_nou = normalize(row[4])
            if "EDUCATIONAL" in departament and "INACTIV" in statut_nou:
                key = (normalize(row[0]), normalize(row[1]))
                if key in logistics_lookup:
                    matches.append(logistics_lookup[key])

    with open("phone_numbers.txt", "w", encoding="utf-8") as out:
        out.write("\n".join(matches))

    print(f"Saved {len(matches)} phone numbers to phone_numbers.txt")

if __name__ == "__main__":
    main()
