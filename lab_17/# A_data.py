# A_data.py
RAW = """Shqipe Kola,17,Tiranë,Python,120
Ardit Hysa,19,Durrës,Excel,80
Elira Daci ,18, Tiranë ,Python, 120
Jon Gega,17,Shkodër,Python,90
Megi Poro,18,Elbasan,Excel,80
,17,Tiranë,Python,120
Erion L,18,Tiranë,Python,abc"""

def parse_csv(raw: str) -> list[tuple[str, int, str, str, float]]:
    rows = raw.split('\n')
    valid_rows = []
    
    for row in rows:
        fields = row.split(',')
        
        # Heqim hapësirat e tepërta dhe kontrollojmë për fusha të plota
        fields = [field.strip() for field in fields]
        
        # Sigurohemi që të ketë 5 fusha dhe që pagesa të jetë një numër
        if len(fields) == 5 and fields[4].replace('.', '', 1).isdigit():
            try:
                # Konvertojmë fushat në formatet përkatëse
                name = fields[0]
                age = int(fields[1])
                city = fields[2]
                course = fields[3]
                payment = float(fields[4])
                
                # Shto rreshtin në listën e vlefshme
                valid_rows.append((name, age, city, course, payment))
            except ValueError:
                continue  # Nëse ka ndodhur gabim, kalojmë te rreshti tjetër
    
    return valid_rows

if __name__ == "__main__":
    valid_rows = parse_csv(RAW)
    print(f"Rreshta të vlefshëm: {len(valid_rows)}")
