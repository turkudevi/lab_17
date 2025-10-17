# C_query.py

def filter_by_course(rows, course: str) -> list:
    return [row for row in rows if row[3].lower() == course.lower()]

def filter_by_city(rows, city: str) -> list:
    return [row for row in rows if row[2].lower() == city.lower()]

def sum_payments(rows) -> float:
    return sum(row[4] for row in rows)

def avg_age(rows) -> float:
    if not rows:
        return -1
    return sum(row[1] for row in rows) / len(rows)

if __name__ == "__main__":
    valid_rows = parse_csv(RAW)
    cleaned_rows = clean_rows(valid_rows)
    
    python_rows = filter_by_course(cleaned_rows, 'Python')
    excel_rows = filter_by_course(cleaned_rows, 'Excel')
    tirane_rows = filter_by_city(cleaned_rows, 'Tiranë')
    
    print(f"Python: {len(python_rows)} regjistrime | Shuma: {sum_payments(python_rows)} EUR")
    print(f"Excel: {len(excel_rows)} regjistrime | Shuma: {sum_payments(excel_rows)} EUR")
    print(f"Tiranë | Mesha e moshës: {avg_age(tirane_rows)}")
