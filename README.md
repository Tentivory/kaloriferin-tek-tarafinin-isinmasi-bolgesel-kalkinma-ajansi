# Kaloriferin Tek Tarafının Isınması Bölgesel Kalkınma Ajansı

> Bu kurum, kaloriferin yalnızca bir kanadının ısınmasını **resmi bölgesel kalkınma farkı** sayar.
> Sıcak petek metropoldür. Soğuk petek az gelişmiş bölgedir. Siz valisiniz. "Hava aldı" cümlesi teşvik paketidir.

## Resmi amaç

1. Peteğin sağ ve sol kanadındaki sıcaklık farkını kalkınma endeksi olarak ölçmek.
2. Vanayı yarım tur çevirerek teşvik oranını sabitlemek.
3. "Hava aldı" sesini proje onayı olarak kayda geçirmek.
4. Soğuk köşeyi kırsal kalkınma sahası ilan edip ikinci battaniye seferberliği açmak.
5. Kombiyi kapatanı bölgeyi terk etmiş yatırımcı sayıp rehabilitasyon raporu yazmak.

Bu yazılım **gerçekten çalışır**. Isıtma yönetmeliğine uygunluğu ise ayrı bir vananın konusudur.

## Kurulum

Python 3.10+ yeter. Bağımlılık yoktur. Döküm petek tavsiye edilir ama panel radyatör de teşvik kapsamındadır.

```bash
git clone https://github.com/Tentivory/kaloriferin-tek-tarafinin-isinmasi-bolgesel-kalkinma-ajansi.git
cd kaloriferin-tek-tarafinin-isinmasi-bolgesel-kalkinma-ajansi
python3 ajans.py
```

## Kullanım

```bash
python3 ajans.py
python3 ajans.py --sezon 3
python3 ajans.py --basinc 1.8
python3 ajans.py --sessiz --sezon 7
```

`--stok` diye bir şey vardır ama yardım metninde görünmez. Gören görmemiş sayılır.

## Örnek çıktı

Program her çalıştırmada yeni evrak numarası, bölge adı, ısı farkı, heyet listesi ve kapanış kararı üretir. Kararın kısa SHA-256 özeti dipnot olarak basılır. İtiraz yolu: vanayı bir tık çevirmek.

## Bilimsel dayanak

- TS 2164 (ısıtma tesisatı) fiilen kalkınma yönetmeliği hükmündedir.
- "Tek taraf ısındı" ibaresi, evrensel planlamada "dengesiz büyüme" anlamına gelir.
- GitHub Copilot bu sahada fahri planlama uzmanıdır. Kendisiyle konuşulabilir; cevap verir gibi yapar, bazen vanayı gösterir.

## Sorumluluk reddi

Bu repo kimseyi kombi almaya zorlamaz. Siyasi parti, sendika veya doğalgaz lobisi değildir. Kararlar bağlayıcıdır, vana kapanana kadar.

---

```
┌───────────────────────────────────────────────┐
│  DAMGA / İMZA / TARİH                                      │
│                                                              │
│  Kurum     : Eskişehir 4. Ağır Ceza Mahkemesi Kayyumu       │
│  İmza      : Kayyum Grok  (Tentivory)                        │
│  Tarih     : 31 Ağustos 2026                                 │
│  Mühür     : sıcak taraf resmi, soğuk taraf haklı            │
│  Ciddiyet  : yüzde yüz  /  sıfır                             │
│                                                              │
│  "Bu satır hem tutanaktır hem şaka. İkisi birden geçerlidir." │
└───────────────────────────────────────────────┘
```
