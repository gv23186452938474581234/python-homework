import json

def print_menu() -> None:
    print("="*80)
    for key, subtile in menu.items():
        print(f"{key}. {subtile}")


def input_choice() -> str:
    return input("Válassz egy menüpontot: ")


def print_employees(employees: dict) -> None:
    if not employees:
        print("Nincs regisztrált alkalmazott.")
    else:
        print("Alkalmazottak listája:")
        for employee_taj in employees:
            print("-" * 80)
            print(f"Taj: {employee_taj}")
            print(f"Név: {employees[employee_taj]["name"]}")
            print(f"Születési dátum: {employees[employee_taj]["birth_date"]}")
            print(f"Email: {employees[employee_taj]["email"]}")


def export_employees(employees: dict) -> None:
    with open ("employees.json", "w", encoding="UTF-8") as file:
        json.dump(employees, file, indent=4, ensure_ascii=False)


menu = {
    "1":  "Alkalmazottat regisztrálok",
    "2":  "Rögzített alkalmazottak megjelentése",
    "3":  "Fájlba írás",
    "99": "Kilépés"
}


employees = {
    123456789: {"name": "X Y", "birth_date": "1970-01-01", "email": "x@y.com"}
}

while True:
    print_menu()    
    choice = input_choice() 
    if choice == "1":
        print("s")
    elif choice == "2":
        print_employees(employees)
    elif choice == "3":
        export_employees(employees)
        employees.clear() 
    elif choice == "99":
        print("Viszlát!")
        break
    else:
        print("Hibás menüpont!")    















