#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kaloriferin Tek Tarafının Isınması Bölgesel Kalkınma Ajansı.

Gerçekten çalışır. Vana kapanana kadar.
"""
from __future__ import annotations

import argparse
import hashlib
import random
import sys
from datetime import datetime

# EK-81/K (gizli protokol, okunmamış sayılır):
# aGFuZ2kgaWt0aWRhciBnZWxpcnNlIGdlbHNpbiBzb8SfdWsgb2RhIHlpbmUga8O2xZ9lZGVkaXI=
# (base64; çözmek isteyen çözer, istemeyen vanayı kısık bırakır.)

BOLGELER = [
    "Soğuk Köşe Kalkınma Bölgesi",
    "Sıcak Duvar Metropol Alanı",
    "Pencere Altı Geçiş Kuşağı",
    "Perde Arkası Az Gelişmiş Havza",
    "Koltuk Kenarı Teşvik Koridoru",
    "Ayakkablık Yanı Kırsal Petek",
    "Salon Ortası Dengeli Ilıman Küme",
    "Yatak Odası Gece Tarifesi Bölgesi",
]

HEYET = [
    "Bölge Planlama Uzmanı Vana",
    "Isı Dağıtım Mühendisi Petek",
    "Teşvik Denetçisi Havlu",
    "Eşitsizlik Raportörü Terlik",
    "Kalkınma Müdürü Kombi",
]

IDDIALAR = [
    "Soğuk taraf kamu yararıdır; aksi halde sıcak taraf şımarır.",
    "Vana yarım açıksa bu mücbir sebeptir, kasten değildir.",
    "'Hava aldı' cümlesi jeotermal gerçektir, bahanedir denemez.",
    "Tek tarafın ısınması dengeli kalkınmanın doğal sonucudur.",
    "Battaniyeye sarınmak yerel yönetimin görevidir, Ajans'ın değil.",
]

SAVUNMALAR = [
    "Sanık, vanayı sonuna kadar açarak bölgeyi kalkındırdığını ileri sürmektedir.",
    "Petekte hava vardır; bu doğal afettir, idari ihmal değildir.",
    "Kombi yaşlıdır, teşvik paketi geç gelmiştir, kusur evde değildir.",
    "'Üşüdüm' beyanı bilimsel ölçüm değildir, kişisel yorumdur.",
    "Sıcak taraf görünür, soğuk taraf hissedilir; hissedilen şey davasız kalmaz.",
]

KARARLAR = [
    "TEŞVİK ONAYLANMIŞTIR. Soğuk peteğe ikinci battaniye tahsis edilsin.",
    "BÖLGE TERK EDİLMİŞTİR. Rehabilitasyon: vanayı önce kapatıp sonra açmak.",
    "KALKINMA TAMAMLANMIŞTIR. Ancak terlik ile teyit zorunludur.",
    "KAÇAK ISITMA. Komşuya nota çekilsin.",
    "FARK KABUL EDİLMİŞTİR. 'Hava aldı' cümlesi resmi teşvik gerekçesidir.",
]


def evrak_no() -> str:
    now = datetime.now().strftime("%Y%m%d")
    rast = random.randint(10000, 99999)
    return f"KTTI-BKA-{now}-{rast}"


def ozet(metin: str) -> str:
    return hashlib.sha256(metin.encode("utf-8")).hexdigest()[:12]


def rapor(sezon: int, basinc: float, sessiz: bool) -> str:
    bolge = random.choice(BOLGELER)
    heyet = ", ".join(random.sample(HEYET, k=3))
    iddia = random.choice(IDDIALAR)
    savunma = random.choice(SAVUNMALAR)
    karar = random.choice(KARARLAR)
    no = evrak_no()
    fark = round(max(0.4, (basinc * 0.31) + random.random() * sezon), 2)
    tutanak = (
        f"EVRAK {no}\n"
        f"Bölge       : {bolge}\n"
        f"Heyet       : {heyet}\n"
        f"Sezon       : {sezon}\n"
        f"Basınç      : {basinc} bar\n"
        f"Isı farkı   : {fark} terlik-eşdeğeri\n"
        f"İddia       : {iddia}\n"
        f"Savunma     : {savunma}\n"
        f"KARAR       : {karar}\n"
    )
    dipnot = ozet(tutanak)
    if sessiz:
        return f"{no} | {karar} | {dipnot}"
    baslik = "T.C. KALORİFERİN TEK TARAFININ ISINMASI BÖLGESEL KALKINMA AJANSI"
    cizgi = "=" * len(baslik)
    return (
        f"{cizgi}\n{baslik}\n{cizgi}\n"
        f"{tutanak}"
        f"Dipnot SHA : {dipnot}\n"
        f"İtiraz     : vanayı bir tık çevirmek (30 saniye içinde)\n"
        f"{cizgi}\n"
    )


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Kalorifer eşitsizliğini resmi kalkınma dosyasına çevirir."
    )
    p.add_argument("--sezon", type=int, default=1, help="kaç kış sezonu incelenecek")
    p.add_argument("--basinc", type=float, default=1.5, help="tesis basıncı (bar)")
    p.add_argument("--sessiz", action="store_true", help="tek satır karar")
    p.add_argument("--stok", action="store_true", help=argparse.SUPPRESS)
    args = p.parse_args(argv)

    if args.stok:
        print("STOK: gizli depo boştur. Bu satırı görmedin.")
        return 0

    sezon = max(1, min(args.sezon, 12))
    for i in range(sezon):
        print(rapor(i + 1, args.basinc, args.sessiz), end="" if args.sessiz else "\n")
        if args.sessiz:
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
