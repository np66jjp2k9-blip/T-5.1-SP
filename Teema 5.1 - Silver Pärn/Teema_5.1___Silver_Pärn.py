#coding: cp1257

# Ülesanne 19. Alg- ja kordarvud

def jagajad(n):  # Loob funktsiooni arvu jagajate leidmiseks
    """Tagastab arvu jagajad peale ühe ja arvu enda."""
    tulemus = []  # Loob tühja listi jagajate jaoks

    for i in range(2, n):  # Kontrollib kõiki täisarve kahest kuni n-1
        if n % i == 0:  # Kontrollib, kas arv jagub ilma jäägita
            tulemus.append(i)  # Lisab leitud jagaja listi

    return tulemus  # Tagastab jagajate listi


def is_prime(n):  # Loob funktsiooni algarvu kontrollimiseks
    """Kontrollib, kas arv on algarv."""
    if n < 2:  # Kontrollib, kas arv on väiksem kui kaks
        return False  # Null ja üks ei ole algarvud

    if len(jagajad(n)) == 0:  # Kontrollib, kas jagajate list on tühi
        return True  # Tagastab True, kui arv on algarv

    return False  # Tagastab False, kui arvul on teisi jagajaid


print("Ülesanne 19. Alg- ja kordarvud")  # Kuvab ülesande pealkirja
print("Kas 7 on algarv?", is_prime(7))  # Kontrollib, kas 7 on algarv
print("Arvu 12 jagajad:", *jagajad(12))  # Kuvab arvu 12 jagajad
print("Kas 12 on algarv?", is_prime(12))  # Kontrollib, kas 12 on algarv
print()  # Eraldab ülesanded tühja reaga


# Ülesanne 20. XOR-krüpteerimine

def XOR_cipher(tekst, võti):  # Loob kahe parameetriga krüpteerimisfunktsiooni
    """Krüpteerib teksti XOR-tehte abil."""
    tulemus = ""  # Loob tühja sõne krüpteeritud teksti jaoks

    for täht in tekst:  # Läbib kõik tekstis olevad märgid
        arv = ord(täht)  # Teisendab märgi Unicode'i arvuliseks väärtuseks
        krüpteeritud = arv ^ võti  # Rakendab arvule võtmega XOR-tehte
        tulemus += chr(krüpteeritud)  # Teisendab arvu tagasi märgiks ja lisab tulemusele

    return tulemus  # Tagastab krüpteeritud teksti


def XOR_uncipher(tekst, võti):  # Loob dekrüpteerimisfunktsiooni
    """Taastab XOR-krüpteeritud teksti."""
    tulemus = ""  # Loob tühja sõne taastatud teksti jaoks

    for täht in tekst:  # Läbib kõik krüpteeritud teksti märgid
        arv = ord(täht)  # Teisendab märgi arvuliseks väärtuseks
        taastatud = arv ^ võti  # Rakendab sama võtmega uuesti XOR-tehte
        tulemus += chr(taastatud)  # Teisendab tulemuse tagasi algseks märgiks

    return tulemus  # Tagastab taastatud teksti


print("Ülesanne 20. XOR-krüpteerimine")  # Kuvab ülesande pealkirja

krüpteeritud = XOR_cipher("Tere", 5)  # Krüpteerib sõna Tere võtmega 5
print("Krüpteeritud:", krüpteeritud)  # Kuvab krüpteeritud sõna
print("Taastatud:", XOR_uncipher(krüpteeritud, 5))  # Taastab algse sõna

krüpteeritud = XOR_cipher("Python", 3)  # Krüpteerib sõna Python võtmega 3
print("Krüpteeritud:", krüpteeritud)  # Kuvab teise krüpteeritud sõna
print("Taastatud:", XOR_uncipher(krüpteeritud, 3))  # Taastab teise sõna
print()  # Eraldab ülesanded tühja reaga


# Ülesanne 21. Parooli kontroll

def password_check(parool):  # Loob parooli kontrollimise funktsiooni
    """Tagastab loendi paroolis puuduvatest nõuetest."""
    puuduvad = []  # Loob tühja listi puuduvate nõuete jaoks
    number = False  # Määrab alguses numbri olemasolu vääraks
    suurtäht = False  # Määrab alguses suurtähe olemasolu vääraks

    if len(parool) < 8:  # Kontrollib, kas paroolis on vähem kui kaheksa märki
        puuduvad.append("vähemalt 8 märki")  # Lisab puuduva nõude listi

    for märk in parool:  # Läbib kõik paroolis olevad märgid
        if märk.isdigit():  # Kontrollib, kas märk on number
            number = True  # Salvestab numbri olemasolu

        if märk.isupper():  # Kontrollib, kas märk on suurtäht
            suurtäht = True  # Salvestab suurtähe olemasolu

    if not number:  # Kontrollib, kas paroolis puudub number
        puuduvad.append("number")  # Lisab puuduva numbri nõude listi

    if not suurtäht:  # Kontrollib, kas paroolis puudub suurtäht
        puuduvad.append("suur täht")  # Lisab puuduva suurtähe nõude listi

    return puuduvad  # Tagastab kõik puuduvad nõuded


print("Ülesanne 21. Parooli kontroll")  # Kuvab ülesande pealkirja
print(password_check("tere12"))  # Kontrollib nõuetele mittevastavat parooli
print(password_check("Tere2026!"))  # Kontrollib nõuetele vastavat parooli
print()  # Eraldab ülesanded tühja reaga


# Ülesanne 22. Fibonacci jada

def fibonacci(n):  # Loob Fibonacci jada genereerimise funktsiooni
    """Tagastab Fibonacci jada n esimest arvu."""
    jada = []  # Loob tühja listi Fibonacci arvude jaoks
    a = 0  # Määrab jada esimese arvu
    b = 1  # Määrab jada teise arvu

    for i in range(n):  # Kordab tsüklit n korda
        jada.append(a)  # Lisab praeguse arvu jadasse
        järgmine = a + b  # Arvutab kahe järjestikuse arvu summa
        a = b  # Liigutab teise arvu esimese arvu kohale
        b = järgmine  # Salvestab arvutatud summa teise arvu kohale

    return jada  # Tagastab valmis Fibonacci jada


print("Ülesanne 22. Fibonacci jada")  # Kuvab ülesande pealkirja
print(fibonacci(9))  # Kuvab Fibonacci jada üheksa esimest arvu
print(fibonacci(15))  # Kuvab Fibonacci jada viisteist esimest arvu
print()  # Eraldab ülesanded tühja reaga


# Ülesanne 23. Suurim ühistegur

def gcd(a, b):  # Loob kahe arvu suurima ühisteguri leidmise funktsiooni
    """Leiab suurima ühisteguri Eukleidese algoritmiga."""
    a = abs(a)  # Muudab esimese arvu mittenegatiivseks
    b = abs(b)  # Muudab teise arvu mittenegatiivseks

    while b != 0:  # Kordab tsüklit seni, kuni b ei võrdu nulliga
        a, b = b, a % b  # Asendab a väärtuse b-ga ja b väärtuse jagamisjäägiga

    return a  # Tagastab leitud suurima ühisteguri


print("Ülesanne 23. Suurim ühistegur")  # Kuvab ülesande pealkirja
print(gcd(48, 18))  # Leiab arvude 48 ja 18 suurima ühisteguri
print(gcd(120, 45))  # Leiab arvude 120 ja 45 suurima ühisteguri
print()  # Eraldab ülesanded tühja reaga


# Lisaülesanne. Funktsioonide menüü

while True:  # Kordab menüüd kuni kasutaja väljumiseni
    print("\nFUNKTSIOONIDE MENÜÜ")  # Kuvab menüü pealkirja
    print("1 - Algarvu kontroll")  # Kuvab algarvu kontrollimise valiku
    print("2 - XOR-krüpteerimine")  # Kuvab krüpteerimise valiku
    print("3 - XOR-dekrüpteerimine")  # Kuvab dekrüpteerimise valiku
    print("4 - Parooli kontroll")  # Kuvab parooli kontrollimise valiku
    print("5 - Fibonacci jada")  # Kuvab Fibonacci jada valiku
    print("6 - Suurim ühistegur")  # Kuvab suurima ühisteguri valiku
    print("0 - Välju")  # Kuvab väljumise valiku

    valik = input("Tee valik: ")  # Salvestab kasutaja menüüvaliku

    try:  # Käivitab koodi koos vigade kontrollimisega

        if valik == "1":  # Kontrollib algarvu valikut
            n = int(input("Sisesta arv (0-1000): "))  # Küsib täisarvu

            if n < 0 or n > 1000:  # Kontrollib arvu lubatud vahemikku
                print("Arv peab olema vahemikus 0-1000!")  # Kuvab veateate
                continue  # Alustab menüüd uuesti

            tulemus = is_prime(n)  # Kutsub välja algarvu kontrollimise funktsiooni

            if tulemus:  # Kontrollib, kas funktsioon tagastas True
                print("Tegemist on algarvuga.")  # Kuvab algarvu teate

            elif n > 1:  # Kontrollib, kas tegemist on kordarvuga
                print("Tegemist on kordarvuga.")  # Kuvab kordarvu teate
                print("Jagajad:", *jagajad(n))  # Kuvab arvu jagajad

            else:  # Rakendub nulli või ühe korral
                print("Arv ei ole alg- ega kordarv.")  # Kuvab vastava teate

            print("Kas on algarv?", tulemus)  # Kuvab funktsiooni tagastatud väärtuse

        elif valik == "2":  # Kontrollib krüpteerimise valikut
            tekst = input("Sisesta krüpteeritav tekst: ")  # Küsib teksti
            võti = int(input("Sisesta võti: "))  # Küsib arvulist võtit
            print("Krüpteeritud:", XOR_cipher(tekst, võti))  # Krüpteerib ja kuvab teksti

        elif valik == "3":  # Kontrollib dekrüpteerimise valikut
            tekst = input("Sisesta krüpteeritud tekst: ")  # Küsib krüpteeritud teksti
            võti = int(input("Sisesta võti: "))  # Küsib algset võtit
            print("Taastatud:", XOR_uncipher(tekst, võti))  # Taastab ja kuvab teksti

        elif valik == "4":  # Kontrollib parooli kontrollimise valikut
            parool = input("Sisesta kontrollitav parool: ")  # Küsib parooli
            puuduvad = password_check(parool)  # Salvestab funktsiooni tagastatud listi

            if len(puuduvad) == 0:  # Kontrollib, kas puuduvate nõuete list on tühi
                print("Parool vastab nõuetele!")  # Kuvab eduka kontrolli teate

            else:  # Rakendub juhul, kui mõni nõue on täitmata
                print("Paroolis puudub:")  # Kuvab puuduvate nõuete pealkirja

                for nõue in puuduvad:  # Läbib kõik puuduvad nõuded
                    print("-", nõue)  # Kuvab iga puuduva nõude eraldi

        elif valik == "5":  # Kontrollib Fibonacci jada valikut
            n = int(input("Mitu Fibonacci arvu soovid? "))  # Küsib arvude kogust

            if n < 0:  # Kontrollib, kas sisestatud arv on negatiivne
                print("Arv ei tohi olla negatiivne!")  # Kuvab veateate
                continue  # Alustab menüüd uuesti

            print("Fibonacci jada:", fibonacci(n))  # Kuvab genereeritud jada

        elif valik == "6":  # Kontrollib suurima ühisteguri valikut
            a = int(input("Sisesta esimene arv: "))  # Küsib esimest täisarvu
            b = int(input("Sisesta teine arv: "))  # Küsib teist täisarvu
            print("Suurim ühistegur:", gcd(a, b))  # Kuvab leitud ühisteguri

        elif valik == "0":  # Kontrollib väljumise valikut
            print("Head aega!")  # Kuvab lõpetamise teate
            break  # Lõpetab menüü tsükli

        else:  # Rakendub tundmatu menüüvaliku korral
            print("Vale valik!")  # Kuvab veateate

    except ValueError:  # Püüab kinni sobimatu väärtuse tõttu tekkinud vea
        print("Vigane sisend!")  # Kuvab veateate programmi sulgemise asemel
print()



