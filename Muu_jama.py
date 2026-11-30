#~  Siin on asjad, mis on loole olulised, aga on liiga erinevad teistest funktsjoonidest

import time
import Intro
import Mini_games

Joe_valib, suva = Mini_games.Joe_toidud()


#? Seikluse ettevalmistus: mängija valib ühe eseme, mille seiklusele kaasa võtab

ESEMED = {
    "1": "haamer",
    "2": "nuga",
    "3": "sai",
    "4": "Coca-Cola",
    "5": "labidas",
    "6": "müts",
    "7": "sall",
    "8": "müstiline võti"
}


def vali_varustus():  # valib mida kaasa võtta
    print("\n=== SEIKLUSE VARUSTUS ===")  # algus tekst (kuvab ekraanile)
    print("Vali üks ese, mille kaasa võtad:\n")

    for number, ese in ESEMED.items():
        print(f"{number}. {ese}")

    valik = input("\nSinu valik: ")

    while valik not in ESEMED:
        print("Sellist eset nimekirjas pole!")
        valik = input("Proovi uuesti: ")

    return ESEMED[valik]


def kontrolli_varustus(ese):
    return ese in ESEMED.values()


def näita_varustust(ese):
    print("\n=== SINU VARUSTUS ===")

    if kontrolli_varustus(ese):
        print(f"Võtsid seiklusele kaasa: {ese}.")
    else:
        print("Sul pole kaasas ühtegi eset.")

    print("Hoia oma eset hoolikalt!")


def kasuta_ese(ese, olukord):
    print("\n=== ESEME KASUTAMINE ===")

    if olukord == "uks":
        if ese == "müstiline võti":
            print("Võti sobib lukuauku. Uks avaneb!")
            return True

        elif ese == "haamer":
            print("Proovid ust haamriga lõhkuda.")
            print("See ei olnud just kõige targem idee.")
            return False

        else:
            print(f"{ese} ei aita sul ust avada.")
            return False

    elif olukord == "nälg":
        if ese == "sai":
            print("Võtad saia ja sööd kõhu täis.")
            return True

        else:
            print("See ese ei aita sul nälga kustutada.")
            return False

    else:
        print("Sa ei oska seda eset praegu kasutada.")
        return False


def seikluse_ettevalmistus():
    print("\nJoe: Enne kui lähme, võta midagi kaasa!")
    print("Joe: Kunagi ei tea, mida meil vaja võib minna.")

    ese = vali_varustus()

    näita_varustust(ese)

    print("\nJoe: Väga hea, nüüd oleme valmis!")
    print("Joe: Lähme teele!")

    return ese


#? Lugu liigub edasi sõltuvalt sellest, mida Joe hommikusöögiks valis

def peale_hommikut():   #todo]  See mõjutab hommikusöögi järgi kuidas lugu edasi liigub

    if Joe_valib == "võileib":
        Intro.kirjuta("""Joe: Ma kuulsin, et ühes kohvikus Plädrikul juhtus midagi. 
        Mõtlesin kuidas see oleks perfektne väike mõistatus mida lahendada.""")
    elif Joe_valib == "peekon munaga":
        Intro.kirjuta("Joe: Mõtlesin, et läheks kahekesi matkama.")
    elif Joe_valib == "puder":
        Intro.kirjuta("Joe: Vanaema soovis tasuta tööjõudu, ta tahtis et kutsuksin su kaasa.")
    elif Joe_valib == "müsli":
        Intro.kirjuta("""Joe: Mul rahad otsas. Ära muretse ma ei tulnud laenu küsima, see kord. 
        Aga mul on hea mõte kuidas raha teenida.""")
