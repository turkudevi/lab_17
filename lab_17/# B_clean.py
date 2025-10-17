# B_clean.py

def normalize_city(city: str) -> str:
    return city.strip().capitalize()

def normalize_course(course: str) -> str:
    return course.strip().capitalize()

def clean_rows(rows: list[tuple[str, int, str, str, float]]) -> list[tuple[str, int, str, str, float]]:
    cleaned_rows = []
    
    for row in rows:
        name, age, city, course, payment = row
        # Normalizojmë qytetin dhe kursin
        city = normalize_city(city)
        course = normalize_course(course)
        
        # Pastrimi i emrit (sigurohemi që të ketë të paktën 2 karaktere jo bosh)
        name = name.strip()
        if len(name.split()) >= 2:
            cleaned_rows.append((name, age, city, course, payment))
    
    return cleaned_rows

if __name__ == "__main__":
    valid_rows = parse_csv(RAW)  # Përdorim funksionin e parse_csv nga Faza A
    cleaned_rows = clean_rows(valid_rows)
    print(cleaned_rows[:3])  # Printimi i 3 rreshtave të parë pas pastrimit
