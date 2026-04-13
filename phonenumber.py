import phonenumbers

numbers = [
    "+2290161234567",      # Bénin ✅
    "0033612345678",     # France (format local avec 00)
    "+1-800-555-0199",   # USA avec tirets
    "07 45 23 89 12",    # France sans indicatif
    "+44 7911 123456",   # UK avec espaces
    "+55 11 91234-5678", # Brésil avec tiret
    "0022967891234",     # Bénin avec 00
    "+2349012345678",    # Nigeria ✅
    "689 12 34 56",      # Polynésie française sans indicatif
    "+33abc612345",      # ❌ invalide caractères
]

for number in numbers :
    try :
        num = phonenumbers.parse(number, None)
        print(num)
        if not phonenumbers.is_valid_number(num) :
            print(f"{num} est invalide")
        else :
            print(f"{num} est valide")
            print(f"Format international : {phonenumbers.format_number(num, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
            print(f"Format E164 : {phonenumbers.format_number(num, phonenumbers.PhoneNumberFormat.E164)}")
    except phonenumbers.NumberParseException as e:
        print(f"Erreur : {e}")
        
    print("###\n")
