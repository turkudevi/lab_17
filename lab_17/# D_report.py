# D_report.py

def as_money(v: float) -> str:
    return f"{v:.2f}"

def city_summary(rows, city: str) -> str:
    city_rows = filter_by_city(rows, city)
    total_payment = sum_payments(city_rows)
    avg_age_value = avg_age(city_rows)
    return (f"Qyteti: {city} | Regjistrime: {len(city_rows)} | "
            f"Shuma: {as_money(total_payment)} EUR | Mesha e moshës: {round(avg_age_value, 2)}")

def course_summary(rows, course: str) -> str:
    course_rows = filter_by_course(rows, course)
    total_payment = sum_payments(course_rows)
    return (f"Kursi: {course} | Regjistrime: {len(course_rows)} | "
            f"Shuma: {as_money(total_payment)} EUR")

if __name__ == "__main__":
    valid_rows = parse_csv(RAW)
    cleaned_rows = clean_rows(valid_rows)
    
    print(course_summary(cleaned_rows, "Python"))
    print(course_summary(cleaned_rows, "Excel"))
    print(city_summary(cleaned_rows, "Tiranë"))
    print(city_summary(cleaned_rows, "Durrës"))
