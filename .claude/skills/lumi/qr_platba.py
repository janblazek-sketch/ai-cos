"""Lumi – generátor české QR platby (SPAYD / „QR Platba“).

Použití:
    python qr_platba.py --ucet "123456789/0800" --castka 1250.50 --vs 2026113 \
        --zprava "Faktura 2026113" --splatnost 2026-12-10 --out qr.png

Účet lze zadat jako české číslo (předčíslí-číslo/kód banky) nebo jako IBAN.
Skript nikdy nic neplatí – jen vytvoří obrázek QR kódu a vypíše řetězec SPD.
"""
import argparse
import re
import sys
import unicodedata


def cz_ucet_na_iban(ucet: str) -> str:
    """Převede '19-2000145399/0800' nebo '2000145399/0800' na IBAN CZ..."""
    m = re.fullmatch(r"\s*(?:(\d{1,6})-)?(\d{2,10})\s*/\s*(\d{4})\s*", ucet)
    if not m:
        raise ValueError(f"Neplatný formát českého účtu: {ucet!r}")
    predcisli, cislo, banka = m.group(1) or "0", m.group(2), m.group(3)
    for cast, vahy in ((predcisli.zfill(6), [10, 5, 8, 4, 2, 1]),
                       (cislo.zfill(10), [6, 3, 7, 9, 10, 5, 8, 4, 2, 1])):
        if sum(int(c) * v for c, v in zip(cast, vahy)) % 11:
            raise ValueError(f"Účet {ucet!r} neprošel kontrolou modulo 11 – zkontroluj opis.")
    bban = banka + predcisli.zfill(6) + cislo.zfill(10)
    kontrola = 98 - int(bban + "123500") % 97  # C=12, Z=35, '00'
    return f"CZ{kontrola:02d}{bban}"


def over_iban(iban: str) -> str:
    iban = iban.replace(" ", "").upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{10,30}", iban):
        raise ValueError(f"Neplatný IBAN: {iban!r}")
    num = "".join(str(int(c, 36)) for c in iban[4:] + iban[:4])
    if int(num) % 97 != 1:
        raise ValueError(f"IBAN {iban!r} neprošel kontrolním součtem – zkontroluj opis.")
    return iban


def bez_diakritiky(text: str) -> str:
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return t.replace("*", " ").upper()[:60]


def spd(iban, castka, mena="CZK", vs=None, ss=None, ks=None, zprava=None, splatnost=None):
    casti = ["SPD", "1.0", f"ACC:{iban}", f"AM:{castka:.2f}", f"CC:{mena}"]
    if splatnost:
        casti.append("DT:" + splatnost.replace("-", ""))
    if zprava:
        casti.append("MSG:" + bez_diakritiky(zprava))
    for klic, hodnota in (("X-VS", vs), ("X-SS", ss), ("X-KS", ks)):
        if hodnota:
            if not str(hodnota).isdigit():
                raise ValueError(f"{klic} musí být jen číslice: {hodnota!r}")
            casti.append(f"{klic}:{hodnota}")
    return "*".join(casti)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ucet", required=True, help="české číslo účtu nebo IBAN")
    p.add_argument("--castka", required=True, type=float)
    p.add_argument("--mena", default="CZK")
    p.add_argument("--vs"); p.add_argument("--ss"); p.add_argument("--ks")
    p.add_argument("--zprava")
    p.add_argument("--splatnost", help="RRRR-MM-DD")
    p.add_argument("--out", default="qr_platba.png")
    a = p.parse_args()

    ucet = a.ucet.strip()
    iban = over_iban(ucet) if ucet[:2].isalpha() else cz_ucet_na_iban(ucet)
    retezec = spd(iban, a.castka, a.mena, a.vs, a.ss, a.ks, a.zprava, a.splatnost)

    import qrcode  # pip install qrcode[pil]
    img = qrcode.make(retezec, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=8, border=4)
    img.save(a.out)
    print(f"IBAN: {iban}")
    print(f"SPD:  {retezec}")
    print(f"QR:   {a.out}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"CHYBA: {e}", file=sys.stderr)
        sys.exit(1)
