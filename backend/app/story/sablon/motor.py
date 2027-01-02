"""Şablon hikâye motoru: dil modeli çağırmadan metin üretir.

Tasarımın iki ilkesi var.

**Birincisi: iskelet haritaya göre değişir.** Sabit bir bölüm dizisi
kullanmak, iki farklı kullanıcının hikâyesini yan yana koyduğunda aynı
hamleleri göstermek demektir - ki "bu hikâye sana özel" iddiasını en hızlı
çürüten şey budur. Bunun yerine bölümler haritada BULUNAN yapılara göre
seçiliyor: yığınlaşması olmayan bir haritada "meclis" bölümü hiç yok,
açısız gök cismi olan bir haritada "yalnız" bölümü var.

**İkincisi: kişi yürür.** Bölümler birer durak; kişi ülkeye girer,
kapıyı açar, karşılaşır, arar. Masalın baş kahramanı edilgen olamaz -
ona bir şeyler olmaz, o bir şeyler yapar. Buna karşılık ÖVÜLMEZ de:
"sen cesursun" cümlesi hem genellik testinden geçemez hem de baş
kahramanlığı yapmaktan değil sıfattan türetir.

**Üçüncüsü: rastgelelik haritadan türetilir.** Aynı harita her zaman aynı
hikâyeyi verir (kişi ikinci kez baktığında metin değişmemeli), ama farklı
haritalar farklı ifadeler seçer.

Bu motorun bilinen sınırı: parça havuzu sonlu. Yeterince çok hikâye yan
yana konursa tekrar eden kalıplar görünür hale gelir. Dil modeli her
seferinde gerçekten yeniden kurar; bu motor kurmaz, birleştirir.
"""
from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional

from ...astro.chart import NatalChart
from ..signature import Signature, collect as imzalari_topla
from . import gokyuzu
from .turkce import (
    belirtme,
    buyuk_harf,
    bulunma,
    de_baglaci,
    gecmis_kopula,
    gunun_vakti,
    iyelik3,
    mekan_bulunma,
    sayi_sifat,
    tarih_yazi,
)
from .sozluk import (
    ACI_ILISKISI,
    ACISAL_NOKTA_ADI,
    EKSIK_ELEMENT,
    ELEMENT_MADDESI,
    KARAKTERLER,
    KAPANISLAR,
    KAPANISLAR_BELIRSIZ,
    KAPANISLAR_GECE,
    MEKANLAR,
)

SABLON_SURUMU = "2.0.0"


@dataclass
class Baglam:
    """Bölüm yazarlarının paylaştığı durum."""

    chart: NatalChart
    ad: Optional[str]
    rastgele: random.Random
    imzalar: Dict[str, List[Signature]]

    # Olgusal bölümde hangi gök cisimleri hakkında ne anlatıldığının
    # defteri. Sembolik bölümler aynı olguyu ikinci kez anlatmasın diye:
    # bir hikâyede aynı şeyin iki kez söylenmesi, metnin parçalardan
    # birleştirildiğini ele veren en belirgin işarettir.
    anlatilanlar: set = None

    # Şimdiye dek yazılmış sahnelerin metni; bir cismin daha önce anılıp
    # anılmadığına bakmak için ("yolda rastladın" demek yerine "görmüştün").
    onceki_metin: str = ""

    # Bir önceki paragraf ("ise" gibi karşıtlık bağlaçları yalnız ona dayanabilir).
    onceki_paragraf: str = ""

    # Omurgada şu an anlatılan durağın gök cisimleri (anahtar). Bölüm,
    # yapı seçerken omurganın seçtiğini izlemeli; yoksa bağlantı cümlesi
    # bir cisme gönderme yapar, sahne başka cisimleri anlatır.
    durak_ilgili: tuple = ()

    def __post_init__(self):
        if self.anlatilanlar is None:
            self.anlatilanlar = set()

    def sec(self, secenekler: List[str]) -> str:
        return self.rastgele.choice(secenekler)

    def karakter(self, anahtar: str) -> str:
        k = KARAKTERLER.get(anahtar)
        return k.unvan if k else anahtar

    def olcumle(self, ad: str) -> str:
        """Bir gök cismini ölçümüyle birlikte anar.

        Masalın ölçümden KOPMAMASI için var. Karakterden her söz edildiğinde
        gerçek konumu da anılırsa okuyucu kendi gökyüzüyle bağını
        kaybetmiyor; aksi hâlde ikinci hareket bağımsız bir masala dönüşüyor
        ve ürünün tek iddiası ("bu senin gökyüzün") görünmez oluyor.
        """
        cisim = next((c for c in self.chart.bodies if c.name_tr == ad), None)
        if cisim is None:
            return ad
        derece = int(cisim.degree_in_sign)
        dakika = int(round((cisim.degree_in_sign - derece) * 60))
        if dakika == 60:
            derece, dakika = derece + 1, 0
        return f"{ad} — {cisim.sign_name_tr} burcunun {derece} derece {dakika} dakikası —"

    @property
    def gunduz(self) -> Optional[bool]:
        """Güneş ufkun üstünde miydi? Saat bilinmiyorsa None.

        Güneş 7-12. evlerdeyse ufkun üstündedir. Anlatı "sabah", "gündüz",
        "hiçbiri görünmüyordu" gibi şeyleri YALNIZCA buna bakarak söyler.
        """
        gunes = self.chart.body("Sun")
        if gunes is None or gunes.house is None:
            return None
        return gunes.house >= 7

    @property
    def an(self) -> str:
        """'o gün' / 'o gece': Güneş'in konumuna uyan zaman ifadesi."""
        if self.gunduz is False:
            vakit = self._vakit()
            if vakit == "akşamı":
                return "o akşam"
            if vakit == "sabahı":
                return "o sabah"
            return "o gece"
        return "o gün"

    def _vakit(self) -> Optional[str]:
        """Saat biliniyorsa günün vakti ('akşamı' vb.), yoksa None."""
        if not self.chart.birth.time_known:
            return None
        vakit = gunun_vakti(self.chart.birth.birth_time.hour)
        # Kış akşamlarında saat "ikindi" aralığında olsa da Güneş batmış
        # olabilir; açılış, "o akşam" ve kapanış hep aynı vakti söylesin.
        if self.gunduz is False and vakit in (
                "öğlesi", "öğleden sonrası", "ikindisi"):
            return "akşamı"
        # Yaz şafağı: saat 03-04 "gece" sayılır ama Güneş doğu ufkunun hemen
        # altındaysa (1. ev) gün ağarıyordur; "o gece" yerine sabah denmeli.
        gunes = self.chart.body("Sun")
        if (self.gunduz is False and vakit == "gecesi"
                and self.chart.birth.birth_time.hour in (3, 4)
                and gunes is not None and gunes.house == 1):
            return "sabahı"
        # Yaz şafağı/alacası: saat "gece" aralığında ama Güneş ufkun üstünde
        # (7-12. ev); açılış "gecesi" derken kapanış "gündüzdü" diyordu.
        if self.gunduz is True and vakit == "gecesi":
            return ("sabahı" if self.chart.birth.birth_time.hour < 12
                    else "akşamı")
        return vakit

    @property
    def yer_kisa(self) -> str:
        return self.chart.birth.place_name.split(",")[0].strip()

    def hitapla(self, devam: str) -> str:
        """Cümleyi kişiye seslenerek ya da doğrudan başlatır.

        Ad yoksa devam cümlesi başa geçtiği için büyük harfle başlamalı;
        düz birleştirme küçük harfle başlayan bir cümle üretiyordu.
        """
        if self.ad:
            return f"{self.ad}, {devam}"
        return devam[0].upper() + devam[1:] if devam else devam


def _tohum(chart: NatalChart) -> int:
    """Haritadan türetilen sabit tohum.

    Julian Day ve koordinatlar birlikte kullanılıyor; aynı anda farklı
    yerlerde doğan iki kişi farklı ifadeler alsın diye.
    """
    return (
        int(chart.instant.julian_day_ut * 100_000)
        ^ int(abs(chart.birth.latitude) * 10_000)
        ^ int(abs(chart.birth.longitude) * 10_000)
    )


def _imzalari_gruplat(chart: NatalChart) -> Dict[str, List[Signature]]:
    gruplar: Dict[str, List[Signature]] = {}
    for imza in imzalari_topla(chart):
        gruplar.setdefault(imza.key, []).append(imza)
    return gruplar


# --------------------------------------------------------------------------
# Bölümler
# --------------------------------------------------------------------------

def bolum_gokyuzu(b: Baglam) -> List[str]:
    """Olgusal açılış. Hiçbir sembolik anlam yok, hepsi doğrulanabilir."""
    ch = b.chart
    i = ch.instant

    if ch.birth.time_known:
        vakit = b._vakit()
        yaz = " O yıl yaz saati uygulanıyordu." if i.is_dst else ""
        acilis = (
            f"{tarih_yazi(ch.birth.birth_date)} {vakit}, {b.yer_kisa} "
            f"üzerinde. Yerel saat {ch.birth.birth_time.strftime('%H:%M')}, "
            f"evrensel zamanda {i.utc.strftime('%H:%M')}.{yaz}"
        )
    else:
        acilis = (
            f"{tarih_yazi(ch.birth.birth_date)}, {b.yer_kisa} üzerinde. "
            "Doğum saati bilinmiyor; bu yüzden gökyüzünün o gün nasıl "
            "döndüğü değil, nerede durduğu anlatılabilir."
        )

    olgular = gokyuzu.topla(ch, en_fazla=5)
    for olgu in olgular:
        b.anlatilanlar.update(olgu.ilgili)

    cumleler = [o.cumle for o in olgular]
    paragraflar = [acilis + " " + " ".join(cumleler[:2])]
    if len(cumleler) > 2:
        paragraflar.append(" ".join(cumleler[2:]))
    paragraflar.append(
        "Buraya kadarı ölçümdür; her satırı başka bir efemeris yazılımıyla "
        "doğrulanabilir. Bundan sonrası değildir. Ama anlatılacak olan, "
        "başka bir gökyüzü değil: aynı diziliş, başka türlü bakılmış hâli."
    )
    return paragraflar


def bolum_ulke(b: Baglam) -> List[str]:
    """Ülkenin maddesi: element dengesi ve eksik element."""
    denge = b.chart.balance
    baskin = denge.dominant_element
    madde, nitelik = ELEMENT_MADDESI.get(baskin or "Su", ("akış", ""))

    sayim = ", ".join(f"{k.lower()} {v}" for k, v in denge.elements.items())
    en_cok = max(denge.elements.values(), default=0)
    esitler = [k for k, v in denge.elements.items() if v == en_cok]
    if len(esitler) == 2:
        # İkili beraberlikte de tek madde baskın denmez (Van 2005: ateş = hava).
        m1, m2 = (ELEMENT_MADDESI[k][0] for k in esitler)
        sonuc = (f"yani ülkenin ağırlığı {m1} ile {m2} arasında eşit "
                 f"paylaşılmıştı; ikisi birbirine denkti.")
    elif len(esitler) >= 3:
        # Üçlü (veya dörtlü) beraberlikte tek bir maddeyi öne çıkarmak yanlış.
        maddeler = [ELEMENT_MADDESI[k][0] for k in esitler if k in ELEMENT_MADDESI]
        liste = ", ".join(maddeler[:-1]) + " ve " + maddeler[-1]
        sonuc = (f"yani ülkenin ağırlığı {liste} arasında eşit "
                 f"paylaşılmıştı; hiçbiri ötekilere baskın çıkamıyordu.")
    else:
        sonuc = (f"yani ülkenin ağırlığı {madde} tarafındaydı; {madde} "
                 f"{nitelik}.")
    ilk = b.hitapla(
        f"şimdi o on gök cismini bir ülkenin sakinleri say; durdukları "
        f"burçları da o ülkenin bölgeleri. Sen o ülkeye girdin ve eşiği "
        f"geçtikten sonra geri dönmedin. Sayım yapıldığında {sayim} "
        f"çıkıyordu, {sonuc}"
    )

    paragraflar = [ilk]
    for eksik in denge.missing_elements:
        secenekler = EKSIK_ELEMENT.get(eksik)
        if secenekler:
            paragraflar.append(
                b.sec(secenekler) + " Ülkeyi baştan sona dolaşıp onu aradın."
            )
    return paragraflar


def _kule_kapanis(b: "Baglam", cisim_adi: str, kurgu: str = "",
                  derece: str = "") -> str:
    """Açısal noktadaki cismin görünürlüğüne uygun kapanış cümlesi.

    Güneş'in ışığında kaybolan cisim (yeni ay, Güneş'e yakın gezegen) için
    "tam orada bulurdun" demek, aynı hikâyedeki "görünmüyordu" ile çelişir.
    """
    from ...astro.aspects import angular_separation

    if kurgu == "bodrum":
        # Dip nokta ufkun çok altındadır; "gökyüzüne bakabilseydin bulurdun"
        # fiziksel olarak yanlış olur.
        # Cümle hemen önce "dipten X derece ötede" diyor; "tam oradaydı" ile
        # (örn. 3,9 derece) çelişmesin.
        try:
            uzak = float(derece.split()[0].replace(",", ".")) >= 3.0
        except (ValueError, IndexError):
            uzak = False
        yer = ("o noktanın çevresinde duruyordu." if uzak
               else "o noktanın hemen yanında duruyordu.")
        return ("Gökyüzünden bakınca onu hiç göremezdin, yerin altındaydı; "
                "ama haritada " + yer)
    if kurgu == "kapı" and b.chart.houses.ascendant is not None:
        # Boylamı Yükselen'den büyük cisim henüz doğmamıştır (ufkun altında).
        # Önceki cümle "ufuktan X derece ötede" der; "tam oradaydı" çelişir.
        for body in b.chart.bodies:
            fark = (body.longitude - b.chart.houses.ascendant + 180.0) % 360.0 - 180.0
            if body.name_tr == cisim_adi and 0 < fark <= 8.0:
                # 3°'den uzaksa "noktanın hemen yanında" abartıdır.
                yakin = ("o noktanın hemen yanında duruyordu." if fark < 3.0
                         else "ufka yakın bir noktada duruyordu.")
                return ("Henüz doğmamıştı, ufkun altındaydı; gökyüzünde "
                        "onu göremezdin, ama haritada " + yakin)
    if kurgu == "arka kapı" and b.chart.houses.ascendant is not None:
        # Boylamı Alçalan'dan küçük cisim (6. ev) batmıştır, ufkun altındadır.
        alcalan = (b.chart.houses.ascendant + 180.0) % 360.0
        for body in b.chart.bodies:
            fark = (body.longitude - alcalan + 180.0) % 360.0 - 180.0
            if body.name_tr == cisim_adi and -8.0 <= fark < 0:
                yakin = ("o noktanın hemen yanında duruyordu." if fark > -3.0
                         else "ufka yakın bir noktada duruyordu.")
                return ("Batmıştı, ufkun altındaydı; gökyüzünde "
                        "onu göremezdin, ama haritada " + yakin)
    gunes = b.chart.body("Sun")
    for body in b.chart.bodies:
        if body.name_tr == cisim_adi and body.key != "Sun" and gunes:
            if angular_separation(body.longitude, gunes.longitude) <= gokyuzu.GORUNMEZLIK_SINIRI:
                # Önceki cümle noktadan "X derece ötede" der; "tam oradaydı" çelişir.
                return ("Gökyüzünde onu seçemezdin, ışığa karışmıştı; "
                        "ama haritada o noktanın hemen yanında duruyordu.")
    try:
        mesafe = float(derece.split()[0].replace(",", "."))
    except (ValueError, IndexError):
        mesafe = 0.0
    if b.gunduz is True:
        # Güneş ufkun üstündeyken gezegenler (Güneş, Ay hariç; Venüs dahil:
        # kapanış "hiçbiri seçilemiyordu" der)
        # seçilemez; kapanıştaki "hiçbiri seçilemiyordu" ile "bulurdun"
        # çelişmesin.
        for body in b.chart.bodies:
            if (body.name_tr == cisim_adi
                    and body.key not in ("Sun", "Moon")):
                yer = ("o noktanın çevresinde duruyordu." if mesafe >= 3.0
                       else "o noktada duruyordu." if mesafe < 1.0
                       else "o noktanın hemen yanında duruyordu.")
                return ("Gün ışığında onu seçemezdin; ama haritada " + yer)
    if mesafe >= 3.0:
        # 3°'den uzaksa "hemen yanında" abartıdır (ufuk sahnelerindeki gibi).
        return ("O anda gökyüzüne bakabilseydin, onu o noktanın "
                "çevresinde bulurdun.")
    if mesafe >= 1.0:
        # Önceki cümle "X derece ötede" der; "tam orada" çelişir.
        return ("O anda gökyüzüne bakabilseydin, onu o noktanın hemen "
                "yanında bulurdun.")
    return "O anda gökyüzüne bakabilseydin, onu tam orada bulurdun."


def _ufuk_uzaklik_ifadesi(referans: str, derece: str) -> str:
    """', batı ufkundan yalnızca 1,2 derece ötede'; tam çizgideyse
    ', tam batı ufkunun çizgisinde' ('0,0 derece ötede' denmez)."""
    if derece.split()[0] == "0,0":
        if "ufkundan" in referans:
            iyelik = referans.replace("ufkundan", "ufkunun")
            return f", tam {iyelik} çizgisinde"
        # "gökyüzünün en tepesinden" -> "tam gökyüzünün en tepesinde"
        return ", tam " + referans[:-len("nden")] + "nde"
    return f", {referans} yalnızca {derece} ötede"


def bolum_kapi(b: Baglam) -> List[str]:
    """Açısal noktalara yakın cisimler: dışarıdan ilk görünen."""
    acisal = b.imzalar.get("angular", [])
    if not acisal:
        return []

    # En yakın iki cismi al; hangi noktaya yakın olduklarını ayrıştır.
    satirlar: List[str] = []
    kullanilan = []
    for imza in acisal[:2]:
        for nokta_adi, nokta in ACISAL_NOKTA_ADI.items():
            if nokta_adi in imza.label:
                kullanilan.append((imza, nokta))
                break

    if not kullanilan:
        return []

    imza, nokta = kullanilan[0]
    kurgu = nokta.ad
    cisim_adi = imza.label.split(",")[0]
    karakter = KARAKTERLER.get(
        next((k for k, v in KARAKTERLER.items() if v.unvan == cisim_adi), ""),
        None,
    )
    rol = karakter.rol if karakter else "orada duran kişi"

    # Ölçüm cümlesini masala taşı: bu cismin ufka olan gerçek uzaklığı
    # zaten olgusal bölümde geçti, burada aynı görüntüye geri dönülüyor.
    derece = ""
    if "uzaklıkta" in imza.label:
        derece = imza.label.split("noktasına")[1].split("uzaklıkta")[0].strip()
        derece = derece.replace(".", ",")   # Türkçe ondalık ayracı

    # Omurga bu sahneyi başka bir sahnenin ardına koyduysa "ilk durak" demek
    # sırayı bozar.
    ilk = (
        "Yürüdün ve ülkenin ağırlık merkezine vardın" not in b.onceki_metin
    )
    durak_cumlesi = (
        f"İlk durağın {kurgu} oldu." if ilk else f"Duraklarından biri de {kurgu} oldu."
    )
    satirlar.append(
        f"{durak_cumlesi} {nokta.varis}; {nokta.ikinci}. "
        f"{buyuk_harf(bulunma(kurgu))} {b.olcumle(cisim_adi)} bekliyordu"
        + (_ufuk_uzaklik_ifadesi(nokta.referans, derece) if derece else "")
        + f": {rol}. {_kule_kapanis(b, cisim_adi, kurgu, derece)}"
    )

    if len(kullanilan) > 1:
        ikinci_imza, ikinci_nokta = kullanilan[1]
        ikinci_adi = ikinci_imza.label.split(",")[0]
        ayrim = None
        yakin = ikinci_nokta.ad == kurgu
        if ikinci_nokta.ad == kurgu:
            from ...astro.aspects import angular_separation
            c1 = next((x for x in b.chart.bodies if x.name_tr == cisim_adi), None)
            c2 = next((x for x in b.chart.bodies if x.name_tr == ikinci_adi), None)
            if c1 and c2:
                ayrim = angular_separation(c1.longitude, c2.longitude)
        if ikinci_nokta.ad == kurgu and ayrim is not None and ayrim > 5.0:
            # Aynı açısal noktaya yakın ama birbirinden uzak: "birkaç adım
            # ötede" demek yanlış olur.
            # 5-8° arası bir bakışa güçlükle sığar; "sığmazdı" abartı olur.
            son = (
                "ikisi aynı bakışa ancak güçlükle sığardı."
                if ayrim <= 8.0 else "ikisi tek bir bakışa sığmazdı."
            )
            yer_cumlesi = (
                f"{ikinci_adi} {de_baglaci(ikinci_adi)} aynı kapının "
                f"yakınındaydı, ama {cisim_adi} ile arasında epey yol "
                f"vardı; {son}"
            )
        elif ikinci_nokta.ad == kurgu:
            yer_cumlesi = (
                f"Yalnız değildi. {ikinci_adi} {de_baglaci(ikinci_adi)} "
                "oradaydı, birkaç adım ötede. İkisinin arasından geçtin."
            )
        else:
            # Başka bir açısal noktaya yakınsa "orada, birkaç adım ötede"
            # demek yanlış olur (Yükselen ile Tepe çeyrek daire uzakta).
            yer_cumlesi = (
                f"{buyuk_harf(bulunma(ikinci_nokta.ad))} ise "
                f"{ikinci_adi} bekliyordu; {cisim_adi} ile {ikinci_adi} tek bir "
                "bakışa sığmazdı."
            )
        if yakin and (ayrim is None or ayrim <= 5.0):
            kapanis = (
                " Hangisinin sana yol gösterdiğini, hangisinin "
                "yalnızca baktığını sonradan da ayıramadın."
            )
        else:
            # Birbirinden uzak iki cisim "ayrılamaz"; ayrı yerlerde beklerler.
            kapanis = (
                " İkisi de seni çağırdı; birine yürüdün, ötekini omzunun "
                "üzerinden gördün."
            )
        satirlar.append(yer_cumlesi + kapanis)
    else:
        satirlar.append(
            f"{cisim_adi} yol gösterdi ama peşinden gitmedi. Ülkeye tek "
            "başına girdin."
        )
    return satirlar


def bolum_meclis(b: Baglam) -> List[str]:
    """Yığınlaşma: ülkenin ağırlık merkezi."""
    yiginlar = b.imzalar.get("stellium_house", []) or b.imzalar.get("stellium_sign", [])
    if not yiginlar:
        return []

    imza = yiginlar[0]
    # İmza etiketinden gök cisimlerini çıkar.
    if ":" in imza.label:
        ham = imza.label.split(":", 1)[1]
        # İmza etiketi anlatıya ait olmayan bir cümle taşıyabiliyor
        # ("Haritanın ağırlık merkezi burası."); ilk cümleden sonrası atılır.
        ham = ham.split(".")[0]
        adlar = [a.strip() for a in ham.split(",")]
    else:
        adlar = []
    adlar = [a for a in adlar if a][:4]
    if len(adlar) < 3:
        return []

    # İmza etiketi "11. evde (topluluk, gelecek tasavvuru, dostluk) ..."
    # biçiminde; ev temasını parantez içinden alıyoruz.
    tema = ""
    if "evde (" in imza.label:
        tema = imza.label.split("evde (")[1].split(")")[0].split(",")[0].strip()

    yer_tarifi = (
        f"{tema} bölgesinde" if tema else "tek bir bölgede"
    )
    # "Kapıda değildi" yalnızca kapı sahnesi anlatıldıysa anlam taşır.
    kapi_ek = "; kapıda değildi" if "İlk durağın" in b.onceki_metin else ""
    # "Dar dilim" yalnızca gerçekten yakınsa doğru; burç/ev yığını 25°'ye
    # kadar yayılabilir, o zaman yayılım dürüstçe söylenir.
    from ...astro.aspects import angular_separation

    boylamlar = [c.longitude for c in b.chart.bodies if c.name_tr in adlar]
    yayilim = max(
        (angular_separation(x, y) for x in boylamlar for y in boylamlar),
        default=0.0,
    )
    if yayilim <= 12:
        dilim = "göğün aynı dar diliminde duruyordu."
    elif yayilim <= 25:
        dilim = (
            "göğün aynı kuşağında duruyordu; en uzak ikisinin arası "
            f"yaklaşık {round(yayilim)} dereceydi."
        )
    else:
        # 25°'yi aşan yayılım için "aynı kuşakta" abartı olur (Eskişehir
        # 2015-09-12 16:30: Güneş–Merkür 33°); geniş yayılım dürüstçe söylenir.
        dilim = (
            "göğün geniş bir kuşağına yayılmışlardı; en uzak ikisinin arası "
            f"yaklaşık {round(yayilim)} dereceydi."
        )
    if "Güneş" in adlar and b.gunduz is False:
        # Güneş ufkun altındaysa "o gece üçü birden gökyüzünde" yanlış olur.
        gunes_b = b.chart.body("Sun")
        digerleri = [
            c for c in b.chart.bodies
            if c.name_tr in adlar and c.key != "Sun"
        ]
        hepsi_gunese_yakin = bool(gunes_b) and all(
            angular_separation(c.longitude, gunes_b.longitude)
            <= gokyuzu.GORUNMEZLIK_SINIRI
            for c in digerleri
        )
        if hepsi_gunese_yakin:
            gokyuzu_cumlesi = (
                "Haritada öyleydiler; Güneş ufkun altında olduğundan "
                f"gökyüzünde seçilemezlerdi ama diziliş yerindeydi: hepsi {dilim}"
            )
        else:
            # Güneş'ten uzak üyeler Güneş battı diye görünmez olmaz;
            # yalnızca Güneş'in kendisi gökte aranamaz.
            gokyuzu_cumlesi = (
                "Haritada öyleydiler; Güneş ufkun altında olduğundan onu "
                f"gökte bulamazdın, ama diziliş yerindeydi: hepsi {dilim}"
            )
    else:
        gokyuzu_cumlesi = (
            f"Gökyüzünde de öyleydiler: {b.an} "
            f"{belirtme(sayi_sifat(len(adlar)))} birden, {dilim}"
        )
    satirlar = [
        f"Yürüdün ve ülkenin ağırlık merkezine vardın{kapi_ek}. "
        f"{buyuk_harf(yer_tarifi)} "
        f"{sayi_sifat(len(adlar))} kişi toplanmıştı: {', '.join(adlar)}. "
        f"{gokyuzu_cumlesi} Kapıyı çalmadan girdin ve "
        "konuşma kesilmedi."
    ]

    # Yığındaki cisimlerden birinin görünmez olması en güçlü ayrıntıdır.
    gunes = b.chart.body("Sun")
    if gunes:
        from ...astro.aspects import angular_separation

        for body in b.chart.bodies:
            # Olgusal bölümde bu cismin görünmezliği zaten anlatıldıysa
            # burada tekrarlamıyoruz.
            if body.key in b.anlatilanlar:
                continue
            if body.name_tr in adlar and body.key != "Sun":
                ayrim = angular_separation(body.longitude, gunes.longitude)
                if ayrim <= gokyuzu.GORUNMEZLIK_SINIRI:
                    k = KARAKTERLER.get(body.key)
                    eylem = k.fiil_anlati if k else "karar verirdi"
                    satirlar.append(
                        f"İçlerinden birini göremedin: {body.name_tr}. "
                        "Güneş'e fazla yakın oturmuştu ve ışık onu yutuyordu. "
                        f"Ağırlığını hissettin, {eylem}; ama yüzünü hiç "
                        "görmedin. Odadan çıkarken orada olup olmadığını "
                        "sordun ve kimse cevap vermedi."
                    )
                    break
    return satirlar


def bolum_yonetici(b: Baglam) -> List[str]:
    """Haritanın yöneticisi: ülkeyi kimin yönettiği."""
    yon = b.imzalar.get("chart_ruler", [])
    if not yon:
        return []

    etiket = yon[0].label
    # "haritanın yöneticisi X. Bu gök cismi ..." kalıbından adı çıkar.
    if "yöneticisi " not in etiket:
        return []
    ad = etiket.split("yöneticisi ")[1].split(".")[0].strip()
    anahtar = next((k for k, v in KARAKTERLER.items() if v.unvan == ad), None)
    if not anahtar:
        return []

    body = b.chart.body(anahtar)
    if not body:
        return []

    mekan = MEKANLAR.get(body.sign_index)
    if not mekan:
        return []
    k = KARAKTERLER[anahtar]
    nerede = mekan_bulunma(mekan.ad, mekan.iyelikli)
    return [
        f"Ülkeyi yönetenin {ad} olduğunu söylediler; ülkenin kapısı onun "
        f"işaretini taşıyordu. Onu aramaya gittin. Gökyüzünde "
        f"{body.sign_name_tr} burcunun {int(body.degree_in_sign)}. "
        f"derecesindeydi; ülkede bunun karşılığı "
        f"{nerede} olmaktı — {mekan.nitelik} bir yer. "
        f"Ülkeyi oradan, uzaktan {k.fiil_anlati}. Neden kapıda durmadığını "
        "sorduğunda, kapının kendisini görmediğini söyledi."
    ]


def _iki_konum(a, b) -> str:
    """İki gök cisminin burç/derece konumunu tekrara düşmeden anlatır."""
    da, db = int(a.degree_in_sign), int(b.degree_in_sign)
    if a.sign_name_tr == b.sign_name_tr:
        if da == db:
            return f"İkisi de {a.sign_name_tr} burcunun {da}. derecesinde duruyordu."
        return (
            f"İkisi de {a.sign_name_tr} burcundaydı: biri {da}., öteki "
            f"{db}. derecesinde duruyordu."
        )
    return (
        f"Biri {a.sign_name_tr} burcunun {da}. derecesinde, öteki "
        f"{b.sign_name_tr} burcunun {db}. derecesinde duruyordu."
    )


def bolum_bag(b: Baglam) -> List[str]:
    """En dar açı: ülkedeki en kesin şey."""
    dar = b.imzalar.get("tight_aspect", [])
    if not dar:
        return []

    # En dar açıyı haritadan doğrudan al; etiket ayrıştırmaya gerek yok.
    adaylar = [
        a for a in b.chart.aspects
        if b.durak_ilgili and {a.body_a, a.body_b} == set(b.durak_ilgili)
    ] or b.chart.aspects
    en_dar = min(adaylar, key=lambda a: a.orb) if adaylar else None
    if not en_dar or en_dar.orb > 1.0:
        return []

    # Aynı iki cisim "kapalı devre" sahnesinde zaten birbirine bağlandıysa
    # onları ikinci kez "yol"da buluşturma.
    _, _, devre = b.onceki_metin.partition("kapalı bir devre buldun:")
    devre = devre.split(".")[0]
    if en_dar.name_a_tr in devre and en_dar.name_b_tr in devre:
        return []

    kalip = b.sec(ACI_ILISKISI.get(en_dar.type_key, ACI_ILISKISI["conjunction"]))
    iliski = kalip.format(a=en_dar.name_a_tr, b=en_dar.name_b_tr)
    sapma = (
        "yarım dereceden azdı"
        if en_dar.orb < 0.5
        else f"{en_dar.orb:.2f} dereceydi"
    )
    a_cisim = next((c for c in b.chart.bodies if c.name_tr == en_dar.name_a_tr), None)
    b_cisim = next((c for c in b.chart.bodies if c.name_tr == en_dar.name_b_tr), None)
    konumlar = ""
    if a_cisim and b_cisim:
        konumlar = " " + _iki_konum(a_cisim, b_cisim)
    # Uçlardan biri gerileyen cisimse "yerinden kımıldamadı" iddiası yanlış olur.
    geri_a = bool(a_cisim and a_cisim.is_retrograde)
    geri_b = bool(b_cisim and b_cisim.is_retrograde)
    if geri_a and geri_b:
        sonuc = (
            "Yolun iki ucu da geriye doğru kayıyordu, yine de yürümek "
            "kolaydı — zor olan, nereye gittiğini bilmemekti."
        )
    elif geri_a or geri_b:
        sonuc = (
            "Yolun uçlarından biri geriye doğru kayıyordu, yine de yürümek "
            "kolaydı — zor olan, nereye gittiğini bilmemekti."
        )
    else:
        sonuc = (
            "Yolun iki ucu da yerinden kımıldamadığı için yürümek "
            "kolaydı — zor olan, nereye gittiğini bilmemekti."
        )
    giris = "Ülkeden geçen dümdüz bir yol vardı ve o yolu yürüdün"
    if en_dar.type_key == "conjunction":
        # Kavuşumda iki cisim aynı noktadadır; "yolun iki ucu" diye ayrı
        # uçlar anlatmak "yan yana oturuyordu" cümlesiyle çelişir.
        if geri_a and geri_b:
            sonuc = (
                "İkisi birlikte geriye doğru kayıyordu, yine de yürümek "
                "kolaydı — zor olan, nereye gittiğini bilmemekti."
            )
        elif geri_a or geri_b:
            sonuc = (
                "İkisinden biri geriye doğru kayıyordu, yine de yürümek "
                "kolaydı — zor olan, nereye gittiğini bilmemekti."
            )
        else:
            sonuc = (
                "İkisi de yerinden kımıldamadığı için yürümek "
                "kolaydı — zor olan, nereye gittiğini bilmemekti."
            )
    if en_dar.type_key == "square":
        # 90° dik açıdır, düz hat değil: "dümdüz yol" ve "yürümek kolaydı"
        # gerilimli bir açıyla çelişir.
        giris = "Ülkede iki yol dik açıyla kesişiyordu ve o kavşakta durdun"
        sonuc = (
            "Yolların uçları birbirine dönmüyordu; kavşakta durmak "
            "kolaydı — zor olan, hangi yöne yürüyeceğini seçmekti."
        )
    return [
        f"{giris}: {iliski}."
        + konumlar
        + f" Tam açıdan sapma {sapma}; ülkedeki hiçbir şey bu kadar düzgün "
        "değildi. "
        + sonuc
    ]


def bolum_yalniz(b: Baglam) -> List[str]:
    """Hiç açı yapmayan gök cismi: ülkenin yalnızı."""
    yalniz = b.imzalar.get("unaspected", [])
    if not yalniz:
        return []

    adlar = [a.strip() for a in yalniz[0].label.split(":")[1].split(",")]
    ad = adlar[0].split("(")[0].strip()
    anahtar = next((k for k, v in KARAKTERLER.items() if v.unvan == ad), None)
    k = KARAKTERLER.get(anahtar or "", None)
    if not k:
        return []
    if ad in b.onceki_metin:
        giris = (
            # "Geri kalanıyla bağı yok" meclis/kule sahnesinde yan yana
            # anılmış cisim için çelişir; yalnızca açı bağı olmadığı söylenir.
            f"{belirtme(ad, ozel_ad=True)} daha önce görmüştün; ama "
            "kimseyle açı kurmuyordu"
        )
    else:
        giris = (
            f"Yolun kenarında birine rastladın: {ad}. Ülkenin geri kalanıyla "
            "hiçbir bağı yoktu"
        )
    return [
        f"{giris}; ne bir ittifakı, ne bir çekişmesi. "
        f"{buyuk_harf(k.yalnizken)}. Yanına oturdun ve bir şey sormadın. "
        "Ülkede onunla konuşan ilk kişi sendin."
    ]


def bolum_geri(b: Baglam) -> List[str]:
    """Gerileyen iç gezegen — ender olan tek gerileme türü."""
    ic = b.imzalar.get("inner_retrograde", [])
    if not ic:
        return []

    parca = ic[0].label.split(":")[1].strip()
    ad = parca.split("(")[0].strip()
    anahtar = next((k for k, v in KARAKTERLER.items() if v.unvan == ad), None)
    k = KARAKTERLER.get(anahtar or "", None)
    if not k or not k.gerilerken:
        return []
    if ad in b.onceki_metin:
        # Aynı cisim meclis/gömülü sahnesinde anılmış: yeni biri gibi tanıtma.
        # "ise" karşıtlık bağlacı: yalnız hemen önceki paragraf bu cismi
        # anıyorsa anlamlı; yoksa (yalnız açılışta geçtiyse) havada kalır.
        if ad in b.onceki_paragraf:
            bas = f"{ad} ise sen ona yaklaştıkça uzaklaşıyordu."
        else:
            bas = f"{ad}, sen ona yaklaştıkça uzaklaşıyordu."
    else:
        bas = f"Bir de {ad} vardı ve sen ona yaklaştıkça o uzaklaşıyordu."
    return [
        f"{bas} Yüzü "
        f"ileriye dönüktü ama adımları geriye gidiyordu: {k.gerilerken}. "
        "Sebebini sormaya kalktığında bir adım daha geriledi. Peşinden "
        "gitmedin; ülkede kovalanmayı istemeyen birinin olduğunu öğrendin."
    ]


def bolum_gomulu(b: Baglam) -> List[str]:
    """Güneş'e gömülü cisim: orada olan ama görülemeyen."""
    gomulu = b.imzalar.get("gunese_gomulu", [])
    if not gomulu:
        return []

    etiket = gomulu[0].label
    if ":" not in etiket:
        return []
    adlar = [a.strip() for a in etiket.split(":")[1].split(".")[0].split(",")]
    ad = adlar[0]
    anahtar = next((k for k, v in KARAKTERLER.items() if v.unvan == ad), None)
    k = KARAKTERLER.get(anahtar or "")
    if not k:
        return []

    # Meclis bölümü bu cismi zaten bir toplantının üyesi olarak anmışsa
    # "bir kişi daha vardı" demek hem tekrar hem çelişki olur.
    yiginlar = (b.imzalar.get("stellium_house", [])
                or b.imzalar.get("stellium_sign", []))
    if yiginlar and ":" in yiginlar[0].label:
        uyeler = yiginlar[0].label.split(":", 1)[1].split(".")[0].split(",")
        if ad in [u.strip() for u in uyeler][:4]:
            return []

    # Önceki bir sahnede "X de oradaydı" diye anılmışsa (kule/kapı ikilisi)
    # aynı kişiyi "bir kişi daha" diye yeniden tanıtmak çelişir (Sivas 1982).
    if f"{ad} de oradaydı" in (b.onceki_metin or ""):
        return []

    # Gece Güneş ufkun altındayken "ışık yutmuştu" anlamsız (Muğla 22:30).
    neden = ("Güneş'e öyle yakın duruyordu ki gökte onu ayırt edecek bir "
             "yer kalmamıştı." if b.gunduz is False else
             "Güneş'e öyle yakın duruyordu ki ışık onu yutmuştu.")
    return [
        f"Ülkede bir kişi daha vardı ve onu hiç göremedin: {ad}. {neden} "
        "Ağırlığını hissettin, "
        f"{k.fiil_anlati}; ama yüzünü hiç görmedin. Onu sorduğunda kimse "
        "orada olmadığını söylemedi; yalnızca kimse onu görmemişti."
    ]


def bolum_tutulma(b: Baglam) -> List[str]:
    """Tutulmada doğmak: motorun bulabildiği en ender olgulardan biri."""
    tutulmalar = (b.imzalar.get("gunes_tutulmasi", [])
                  or b.imzalar.get("ay_tutulmasi", []))
    if not tutulmalar:
        return []

    gunes_mi = bool(b.imzalar.get("gunes_tutulmasi"))
    if gunes_mi and b.gunduz is False:
        sahne = (
            "Sen geldiğinde Güneş ile Ay aynı hizadaydı. Güneş ufkun "
            "altındaydı ve gece zaten karanlıktı; ama gökyüzünün öteki "
            "yüzünde bir tutulma hazırlanıyordu. Ülkeye, ışığın en "
            "kırılgan olduğu aralıkta girdin."
        )
    elif gunes_mi:
        sahne = (
            "Sen geldiğinde Güneş ile Ay aynı hizadaydı ve Ay düğümüne de "
            "çok yakındı: tutulma mevsimiydi. Ay, Güneş'in önünden "
            "geçebilecek kadar tam hizadaydı. Ülkeye, ışığın kesilmeye en "
            "yakın olduğu aralıkta girdin."
        )
    else:
        sahne = (
            "Sen geldiğinde Dünya'nın gölgesi Ay'ın üstüne düşüyordu. "
            "Dolunaydı ve dolunay kararıyordu. Ülkeye, gökyüzünün en parlak "
            "şeyinin söndüğü gece girdin."
        )
    return [sahne + " Bu her gece olan bir şey değildi; olması için üç "
            "cismin aynı hizaya gelmesi gerekiyordu ve o gün geldiler."]


def bolum_t_kare(b: Baglam) -> List[str]:
    """Üç köşeli gerilim: iki karşıt ve ikisiyle de çekişen üçüncü."""
    desen = b.imzalar.get("t_kare", [])
    if not desen:
        return []
    etiket = desen[0].label
    if "deseni: " not in etiket:
        return []
    govde = etiket.split("deseni: ")[1].rstrip(".")
    return [
        f"Ülkenin en gergin köşesine vardın. {buyuk_harf(govde)}. "
        "Üçünü aynı odaya sokmayı denedin ve olmadı; ikisi susunca üçüncüsü "
        "konuşuyordu. Sonunda anladın ki bu üçlü çözülmüyor, yalnızca "
        "taşınıyor."
    ]


def bolum_ucgen(b: Baglam) -> List[str]:
    """Kapalı devre: birbirine üçgen açı yapan üç cisim."""
    desen = b.imzalar.get("buyuk_ucgen", [])
    if not desen:
        return []
    etiket = desen[0].label
    if "deseni: " not in etiket:
        return []
    govde = etiket.split("deseni: ")[1].split(";")[0]
    # Etiket şimdiki zamanda; anlatı geçmiş zamanda akıyor.
    govde = govde.replace("açı yapıyor", "açı yapıyordu")
    return [
        f"Sonra kapalı bir devre buldun: {govde}. Üçü arasında dolaşan bir "
        "şey vardı ve dışarı çıkmıyordu. İçine girmen gerekmedi; zaten "
        "içindeydin ve bunu fark etmen zaman aldı."
    ]


def bolum_kase(b: Baglam) -> List[str]:
    """Gökyüzünün yarısının boş olması."""
    desen = b.imzalar.get("kase_sekli", [])
    if not desen:
        return []
    etiket = desen[0].label
    bos = ""
    if "derecelik kısmı bomboş" in etiket:
        bos = etiket.split("gökyüzünün ")[1].split(" derecelik")[0]
    return [
        "Ülkenin bir yarısında kimse yoktu. Herkes öbür yarıya toplanmıştı"
        + (f"; gökyüzünün {bos} derecelik kısmı bomboştu" if bos else "")
        + ". Boş tarafa yürüdün ve geri döndün, çünkü orada dönülecek bir "
        "şey yoktu."
    ]


def bolum_kapanis(b: Baglam) -> List[str]:
    """Varış. Masal biter ama sonuçlanmaz; kapanış hüküm değil, sahnedir."""
    eksik = b.chart.balance.missing_elements
    if eksik:
        kapanis = (
            f"Aradığın şeyi ülkede bulamadın. {eksik[0]} hiçbir yerde yoktu "
            "ve olmayacaktı. Çıkarken, onu içeri kendinin getirmiş olduğunu "
            "fark ettin."
        )
    else:
        havuz = {True: KAPANISLAR, False: KAPANISLAR_GECE,
                 None: KAPANISLAR_BELIRSIZ}[b.gunduz]
        kapanis = b.sec(havuz).format(yer=b.yer_kisa)
        # Güneş ufkun altında ama saat sabah (şafak): "o gece" yanlış olur.
        if b.gunduz is False and b._vakit() == "sabahı":
            kapanis = (kapanis.replace("O gece", "O sabah")
                       .replace("o gece", "o sabah")
                       .replace("gece vardı", "şafak sökmemişti"))
        # Akşam (19-23, Güneş batmış): açılış "akşamı" diyorsa kapanış "gece"
        # demesin.
        elif b.gunduz is False and b._vakit() == "akşamı":
            kapanis = (kapanis.replace("O gece", "O akşam")
                       .replace("o gece", "o akşam")
                       .replace("gece vardı", "akşam olmuştu"))
    return [kapanis]


# Yapı anahtarı -> o yapıyı anlatan bölüm. Sıra burada DEĞİL: bölümlerin
# hangisinin yazılacağını ve hangi sırayla geleceğini anlatı omurgası
# belirliyor (bkz. story/omurga.py). Sabit bir sıra, her haritada aynı
# hamleleri tekrarlamak demekti.
BOLUM_KAYDI: Dict[str, Callable[[Baglam], List[str]]] = {
    "gunes_tutulmasi": bolum_tutulma,
    "ay_tutulmasi": bolum_tutulma,
    "angular": bolum_kapi,
    "gunese_gomulu": bolum_gomulu,
    "stellium_house": bolum_meclis,
    "stellium_sign": bolum_meclis,
    "t_kare": bolum_t_kare,
    "buyuk_ucgen": bolum_ucgen,
    "kase_sekli": bolum_kase,
    "tight_aspect": bolum_bag,
    "unaspected": bolum_yalniz,
    "inner_retrograde": bolum_geri,
    "chart_ruler": bolum_yonetici,
}

# İki durak ortak bir gök cismine değdiğinde araya konan bağlantı. Bu
# olmadan bölümler birbirine değmeyen sahneler gibi duruyor; omurganın
# bütün amacı metni tek bir akışa çevirmek.
ZINCIR_GIRISLERI = [
    "Aynı {ad} bir kez daha karşına çıktı.",
    "{ad} yine oradaydı.",
    "Yolun burasında {ad} ile tekrar karşılaştın.",
]


def _baslik(b: Baglam) -> str:
    """Başlığı haritanın en belirgin yapısından türetir."""
    denge = b.chart.balance
    if denge.missing_elements:
        eksik = denge.missing_elements[0]
        # Eksik öğe iyelikli kalıpta kullanılır: "Havası olmayan ülke"
        # (belirtme hâli "Havayı" bozuk olurdu); "Su" düzensizdir: "Suyu".
        iyelikli = {"Su": "Suyu"}.get(eksik) or iyelik3(eksik)
        return f"{iyelikli} Olmayan Ülke"
    if b.imzalar.get("angular"):
        return "Kapıda Duranlar"
    if b.imzalar.get("stellium_house") or b.imzalar.get("stellium_sign"):
        return "Tek Bir Bölgede Toplananlar"
    if b.imzalar.get("unaspected"):
        return "Kimseyle Konuşmayan"
    return "O Gece Gökyüzü" if b.gunduz is False else "O Günün Gökyüzü"


def uret(chart: NatalChart, ad: Optional[str] = None) -> tuple:
    """Haritadan (başlık, gövde) üretir. Hiçbir ağ çağrısı yapmaz.

    Bölüm sırası anlatı omurgasından geliyor: motor, ortak gök cisimleri
    üzerinden birbirine bağlanan yapıları seçip o sırayla anlatıyor.
    Sabit bir sıra kullanmak, her haritada aynı hamleleri tekrarlamak ve
    birbirine değmeyen sahneler üretmek demekti.
    """
    from ..omurga import kur as omurga_kur

    baglam = Baglam(
        chart=chart,
        ad=ad or chart.birth.name,
        rastgele=random.Random(_tohum(chart)),
        imzalar=_imzalari_gruplat(chart),
    )

    paragraflar: List[str] = []
    paragraflar.extend(p for p in bolum_gokyuzu(baglam) if p)
    paragraflar.extend(p for p in bolum_ulke(baglam) if p)

    omurga = omurga_kur(chart)
    yazilanlar = set()
    onceki_sahne = ""
    for durak in omurga.duraklar:
        bolum = BOLUM_KAYDI.get(durak.imza.key)
        if bolum is None or bolum in yazilanlar:
            continue
        baglam.onceki_metin = " ".join(paragraflar)
        baglam.onceki_paragraf = paragraflar[-1] if paragraflar else ""
        baglam.durak_ilgili = tuple(durak.imza.ilgili)
        parcalar = [p for p in bolum(baglam) if p]
        if not parcalar:
            continue
        yazilanlar.add(bolum)

        # Bu durak bir öncekiyle ortak cisme değiyorsa metinde de bağla.
        # Ama bölüm zaten o cismi ilk cümlesinde anıyorsa bağlantı cümlesi
        # gereksiz tekrar olur: "Aynı Güneş bir kez daha karşına çıktı.
        # Ülkede bir kişi daha vardı: Neptün. Güneş'e öyle yakın ki…"
        if durak.ortak_cisimler:
            karakter = KARAKTERLER.get(durak.ortak_cisimler[0])
            zaten_geciyor = karakter and karakter.unvan in parcalar[0][:150]
            # "yine/tekrar" ancak cisim önceki sahnede gerçekten anıldıysa
            # doğru; bazı bölümler (ör. kâse) ortak cismi adıyla anmıyor.
            onceden_anildi = karakter and karakter.unvan in onceki_sahne
            # Yeni sahnede de anılmıyorsa "X yine oradaydı" havada kalır
            # (Erzurum 1995: bağlantı Merkür, sahnede Ay-Uranüs-Neptün).
            yeni_sahnede_var = karakter and karakter.unvan in " ".join(parcalar)
            if (karakter and onceden_anildi and yeni_sahnede_var
                    and not zaten_geciyor):
                giris = baglam.sec(ZINCIR_GIRISLERI).format(ad=karakter.unvan)
                parcalar[0] = giris + " " + parcalar[0]
        paragraflar.extend(parcalar)
        onceki_sahne = " ".join(parcalar)

    paragraflar.extend(p for p in bolum_kapanis(baglam) if p)
    return _baslik(baglam), "\n\n".join(paragraflar)

