"""Şablon hikâye motoru testleri."""
from __future__ import annotations

import re
from datetime import date, time

import pytest

from app.astro.chart import BirthInput, calculate_chart
from app.story.sablon.gokyuzu import topla
from app.story.sablon.motor import uret

SAATLI = calculate_chart(BirthInput(
    birth_date=date(2003, 7, 3), birth_time=time(9, 0),
    latitude=37.7765, longitude=29.0864, place_name="Denizli", name="Gülheda"))
SAATSIZ = calculate_chart(BirthInput(
    birth_date=date(2003, 7, 3), birth_time=None,
    latitude=37.7765, longitude=29.0864, place_name="Denizli"))
BASKA = calculate_chart(BirthInput(
    birth_date=date(1995, 12, 21), birth_time=time(23, 45),
    latitude=41.0082, longitude=28.9784, place_name="İstanbul", name="Deneme"))


def test_ayni_harita_ayni_hikayeyi_verir():
    """Kişi ikinci kez baktığında metin değişmemeli."""
    assert uret(SAATLI) == uret(SAATLI)


def test_farkli_haritalar_farkli_hikaye_verir():
    assert uret(SAATLI)[1] != uret(BASKA)[1]


def test_saatsiz_haritada_kapi_bolumu_yazilmaz():
    """Yükselen yoksa açısal yapı da yoktur; uydurulmamalı."""
    _, govde = uret(SAATSIZ)
    assert "Her ülkenin bir kapısı" not in govde
    assert "Doğum saati bilinmiyor" in govde


def test_iskelet_haritaya_gore_degisir():
    """Bölümlerin varlığı haritaya bağlı; sabit dizi kullanılmıyor."""
    a = uret(SAATLI)[1].split("\n\n")
    b = uret(BASKA)[1].split("\n\n")
    assert len(a) != len(b) or a[3] != b[3]


def test_olgusal_bolum_dogrulanabilir_sayilar_icerir():
    _, govde = uret(SAATLI)
    acilis = govde.split("Buraya kadarı ölçümdür")[0]
    assert "09:00" in acilis and "06:00" in acilis
    assert "3 Temmuz 2003" in acilis


def test_olgusal_bolum_sembolik_bolumden_ayrilir():
    _, govde = uret(SAATLI)
    assert "Buraya kadarı ölçümdür" in govde
    assert "Bundan sonrası değildir" in govde


def test_ad_verilirse_hikayede_gecer():
    _, govde = uret(SAATLI)
    assert "Gülheda" in govde


def test_ad_verilmezse_isim_uydurulmaz():
    _, govde = uret(SAATSIZ)
    assert "Gülheda" not in govde


def test_gorunmez_cisimler_tek_cumlede_birlestirilir():
    """Aynı kalıbı arka arkaya tekrarlamak şablon kokusudur."""
    olgular = topla(SAATLI, en_fazla=8)
    gorunmez = [o for o in olgular if o.anahtar == "gorunmezler"]
    assert len(gorunmez) <= 1


def test_ayni_olgu_iki_kez_anlatilmaz():
    """Olgusal bölümde anlatılan cisim, sembolik bölümde tekrarlanmamalı."""
    _, govde = uret(SAATLI)
    # "ışığın içinde kaybolmuştu" kalıbı yalnızca bir kez geçmeli
    assert govde.count("ışığın içinde") <= 1


def test_dilbilgisi_bilinen_bozuk_bicimleri_uretmiyor():
    """Şablonla Türkçe üretimin tipik kırılmaları."""
    # Kalıp değil, KESİN yanlış biçimler aranıyor. "Jüpiter de" ve
    # "Güneş'ti" doğru biçimlerdir; onları yakalayan bir desen testi
    # kullanılamaz hale getirir.
    bozuklar = [
        "Topraki", "Havai", "Suı",              # yumuşama/uyum hataları
        "Ay'ti", "Merkür'ti", "Jüpiter'tı",     # yanlış ek-fiil
        "Mars de", "Ay de", "Venüs da",         # yanlış de/da
        "sısında", "sıda", "geçidide",          # çift iyelik
        "olan olan", "değildir olan",           # şablon artığı
        "bodrumsı", "kapısı olur; dışarıdan gelen önce oradan bakar ve ülke "
        "hakkındaki ilk şeyi hep oradan öğrenir. Senin ülkende kapısıda",
    ]
    for harita in (SAATLI, SAATSIZ, BASKA):
        _, govde = uret(harita)
        for bozuk in bozuklar:
            assert bozuk not in govde, f"bozuk biçim: {bozuk}"


def test_cumleler_buyuk_harfle_baslar():
    # Ayırıcı, ardından büyük harf gelmesini şart koşuyor: "10. derecesinde"
    # gibi sıra sayıları cümle sonu değildir. TTS parçalayıcısı da aynı
    # kuralı kullanıyor (bkz. app/tts/chunking.py).
    ayirici = r"(?<=[.!?])\s+(?=[A-ZÇĞİÖŞÜ])"
    for harita in (SAATLI, SAATSIZ, BASKA):
        _, govde = uret(harita)
        for cumle in re.split(ayirici, govde.replace("\n", " ")):
            c = cumle.strip()
            if len(c) > 20 and c[0].isalpha():
                assert c[0].isupper(), f"küçük harfle başlıyor: {c[:40]}"


def test_hicbir_ag_cagrisi_yapilmaz(monkeypatch):
    """Motor tamamen çevrimdışı olmalı."""
    import httpx

    def patla(*a, **k):
        raise AssertionError("şablon motoru ağa çıkmamalı")

    monkeypatch.setattr(httpx, "post", patla)
    monkeypatch.setattr(httpx, "get", patla)
    uret(SAATLI)


# --------------------------------------------------------------------------
# Masal biçimi (v2.0.0): kişi baş kahraman
# --------------------------------------------------------------------------

def test_kisi_edilgen_degil_eden_taraf():
    """Masalın baş kahramanı bir şeyler YAPAR; ona bir şeyler olmaz."""
    _, govde = uret(SAATLI)
    eylemler = ["girdin", "açtın", "yürüdün", "vardın", "gittin", "geçtin"]
    bulunan = [e for e in eylemler if e in govde]
    assert len(bulunan) >= 3, f"kişi yeterince eylemde bulunmuyor: {bulunan}"


def test_kisi_ovulmez():
    """Övgü hem genellik testinden geçemez hem baş kahramanlığı sıfattan
    türetir. Baş kahraman överek değil yaparak baş kahraman olur."""
    ovguler = ["cesursun", "özelsin", "güçlüsün", "lidersin", "duygusalsın",
               "sezgilerin güçlü", "yeteneklisin", "zekisin"]
    for harita in (SAATLI, SAATSIZ, BASKA):
        _, govde = uret(harita)
        for ovgu in ovguler:
            assert ovgu not in govde, f"övgü bulundu: {ovgu}"


def test_masal_esikle_baslar_varisla_biter():
    _, govde = uret(SAATLI)
    paragraflar = govde.split("\n\n")
    olgusal_son = next(i for i, p in enumerate(paragraflar)
                       if "Buraya kadarı ölçümdür" in p)
    yolculuk = "\n".join(paragraflar[olgusal_son + 1:])
    assert "girdin" in yolculuk        # eşik
    assert paragraflar[-1]             # varış paragrafı var


def test_eksik_element_arayisa_donusur():
    """Eksik element motorun elindeki en güçlü malzeme: aranan şey."""
    _, govde = uret(SAATLI)   # bu haritada Toprak eksik
    assert "aradın" in govde
    assert "bulamadın" in govde


def test_gelecekten_soz_edilmez():
    """Kehanet yok: masal geçmiş ve şimdiki zamanda kalmalı."""
    gelecek = ["olacaksın", "yapacaksın", "bulacaksın", "göreceksin",
               "kazanacaksın", "seni bekliyor"]
    for harita in (SAATLI, SAATSIZ, BASKA):
        _, govde = uret(harita)
        for kalip in gelecek:
            assert kalip not in govde, f"gelecek zaman ifadesi: {kalip}"


def test_masal_olcumden_kopmaz():
    """Ürünün tek iddiası 'bu senin gökyüzün'. Masal ölçümden koparsa
    geriye herhangi bir masal kalır ve iddia görünmez olur."""
    _, govde = uret(SAATLI)
    yolculuk = govde.split("Bundan sonrası değildir")[1]
    # Sembolik bölümde de gerçek derece/burç bilgisi geçmeli
    assert "derece" in yolculuk
    assert any(burc in yolculuk for burc in
               ["Aslan", "Yengeç", "İkizler", "Balık", "Kova", "Yay"])


def test_gecis_ayni_gokyuzune_isaret_eder():
    """Geçiş bir duvar değil menteşe: 'şimdi uydurma başlıyor' değil,
    'aynı gökyüzü, ikinci kez'."""
    _, govde = uret(SAATLI)
    assert "aynı diziliş" in govde


def test_acisal_nokta_referansi_astronomik_olarak_dogru():
    """Yükselen ufuktadır ama Tepe noktası ufuk değil, gökyüzünün en
    yüksek yeridir. Hepsine 'ufuktan' demek metni yanlış yapar."""
    from app.story.sablon.sozluk import ACISAL_NOKTA_ADI
    assert "ufk" in ACISAL_NOKTA_ADI["Yükselen"].referans
    assert "ufk" not in ACISAL_NOKTA_ADI["Tepe noktası"].referans
    assert "tepe" in ACISAL_NOKTA_ADI["Tepe noktası"].referans


def test_mekan_fiil_ve_edat_uyumlu():
    """Kapı AÇILIR (onu), kuleye ÇIKILIR (oraya).

    Edatı sabitleyip yalnızca fiili değiştirmek "oraya sen açtın" gibi
    bozuk cümleler üretiyordu; bu yüzden tam cümle saklanıyor.
    """
    from app.story.sablon.sozluk import ACISAL_NOKTA_ADI
    assert ACISAL_NOKTA_ADI["Yükselen"].varis == "Onu sen açtın"
    assert ACISAL_NOKTA_ADI["Tepe noktası"].varis == "Oraya sen çıktın"
    assert ACISAL_NOKTA_ADI["Dip nokta"].varis == "Oraya sen indin"


def test_bolum_sirasi_omurgadan_gelir():
    """Sabit bir sıra, her haritada aynı hamleleri tekrarlamak demekti."""
    from app.story.omurga import kur as omurga_kur
    from app.story.sablon.motor import BOLUM_KAYDI

    for harita in (SAATLI, BASKA):
        omurga = omurga_kur(harita)
        beklenen = []
        for durak in omurga.duraklar:
            bolum = BOLUM_KAYDI.get(durak.imza.key)
            if bolum and bolum not in beklenen:
                beklenen.append(bolum)
        assert beklenen, "omurgadan hiç bölüm türetilemedi"


def test_turkce_buyuk_harf_hatasi_metne_sizmaz():
    """'Içsel' gibi biçimler metni anında yabancı gösterir."""
    for harita in (SAATLI, SAATSIZ, BASKA):
        _, govde = uret(harita)
        for bozuk in ("Içsel", "Ilişki", "Iki ", "Ilk "):
            assert bozuk not in govde, f"yanlış büyük harf: {bozuk}"


def test_zincir_girisi_gereksiz_tekrar_etmez():
    """Bölüm ortak cismi zaten anıyorsa bağlantı cümlesi eklenmemeli."""
    for harita in (SAATLI, BASKA):
        _, govde = uret(harita)
        assert govde.count("bir kez daha karşına çıktı") <= 1


def test_sablon_motorunda_python_capitalize_kullanilmaz():
    """Gizli tuzak: capitalize() bugün zararsız olabilir ama sözlüğe
    'i' ile başlayan bir metin eklendiği an sessizce bozulur. Türkçe
    metin üreten hiçbir yerde kullanılmamalı."""
    import pathlib

    kok = pathlib.Path(__file__).resolve().parents[1] / "app" / "story"
    suclular = []
    for yol in kok.rglob("*.py"):
        icerik = yol.read_text(encoding="utf-8")
        for no, satir in enumerate(icerik.splitlines(), start=1):
            if ".capitalize()" in satir and not satir.lstrip().startswith("#"):
                # Açıklama metinlerinde geçmesi serbest.
                if "`str.capitalize()`" in satir or "Python'un" in satir:
                    continue
                suclular.append(f"{yol.name}:{no}")
    assert not suclular, f"capitalize() kullanımı: {suclular}"


def test_gece_dogumunda_gunduz_ve_sabah_iddiasi_yok():
    """Güneş ufkun altındaysa (gece 23:45) 'gündüzdü', 'o sabah' denmez.

    Kars, 02.11.1994 23:45: Güneş 3. evde. Eski metin 'o sabah dördü birden',
    'Kars üstünde gündüzdü' ve 'gündüz kısa bir süre karardı' diyordu.
    """
    gece = calculate_chart(BirthInput(
        birth_date=date(1994, 11, 2), birth_time=time(23, 45),
        latitude=40.6013, longitude=43.0975, place_name="Kars"))
    assert gece.body("Sun").house < 7
    baslik, govde = uret(gece)
    for yasak in ("o sabah", "O sabah", "gündüzdü", "gündüz kısa"):
        assert yasak not in govde
    assert "Sabah" not in baslik


def test_gunduz_dogumunda_gece_ifadesi_yok():
    _, govde = uret(SAATLI)
    assert "o gece" not in govde.lower()


def test_saatsiz_haritada_gorunurluk_iddiasi_yok():
    """Saat yoksa Güneş'in nerede olduğu bilinmez: 'gündüzdü' denmez."""
    _, govde = uret(SAATSIZ)
    assert "gündüzdü" not in govde and "o gece" not in govde.lower()


def test_ayni_burctaki_kavusum_tekrarlanan_konum_yazmaz():
    """Erzurum, 22.08.1968 03:30: Merkür–Jüpiter ikisi de Başak 12°.

    Eski metin 'Biri Başak burcunun 12. derecesinde, öteki Başak burcunun
    12. derecesinde duruyordu' diyordu.
    """
    harita = calculate_chart(BirthInput(
        birth_date=date(1968, 8, 22), birth_time=time(3, 30),
        latitude=39.9055, longitude=41.2658, place_name="Erzurum"))
    _, govde = uret(harita)
    assert "İkisi de Başak burcunun 12. derecesinde" in govde
    assert not re.search(r"Biri (\w+) burcunun \d+\. derecesinde, öteki \1 burcunun", govde)


def test_toplantidaki_cisim_gomulu_kisi_olarak_ikinci_kez_anilmaz():
    """Diyarbakır 1972: Venüs hem toplantıda hem 'bir kişi daha' diye geçiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1972, 6, 17), birth_time=time(7, 40),
        latitude=37.9144, longitude=40.2306, place_name="Diyarbakır"))
    _, govde = uret(harita)
    assert "Venüs" in govde
    assert "bir kişi daha vardı" not in govde


def test_farkli_acisal_noktalardaki_ikinci_cisim_orada_denmez():
    """Malatya 2004-08-19 15:05: Ay Tepe'de, Plüton Yükselen'de.

    Eski metin 'Plüton da oradaydı, birkaç adım ötede' diyordu; oysa ikisi
    gökyüzünün zıt uçlarındaydı.
    """
    harita = calculate_chart(BirthInput(
        birth_date=date(2004, 8, 19), birth_time=time(15, 5),
        latitude=38.3552, longitude=38.3095, place_name="Malatya"))
    _, govde = uret(harita)
    assert "Plüton" in govde
    assert "Plüton de oradaydı" not in govde and "Plüton da oradaydı" not in govde
    assert "Kapıda ise Plüton bekliyordu" in govde


def test_farkli_acisal_noktadaki_ikinci_cisim_yalniz_degildi_demez():
    """Sivas 1968-05-02 19:30: Mars Alçalan'da, Neptün Yükselen'de.

    İkisi zıt uçtaydı; 'Yalnız değildi' aynı yerde olduklarını ima ediyordu.
    """
    harita = calculate_chart(BirthInput(
        birth_date=date(1968, 5, 2), birth_time=time(19, 30),
        latitude=39.7477, longitude=37.0179, place_name="Sivas"))
    _, govde = uret(harita)
    assert "Kapıda ise Neptün bekliyordu" in govde
    assert "Yalnız değildi. Kapıda" not in govde
    assert "Başka bir noktada da biri bekliyordu" not in govde


def test_gorunmeyen_cisimler_bozuk_kalibi_kullanmaz():
    """Sinop 1982-11-11 08:25: dört cisim Güneş'in ışığında kaybolmuştu.

    Eski metin 'gökyüzünde tam olarak görünmüyorlardı' diyordu; 'tam olarak
    görünmemek' anlamsız bir kalıptı.
    """
    harita = calculate_chart(BirthInput(
        birth_date=date(1982, 11, 11), birth_time=time(8, 25),
        latitude=42.0231, longitude=35.1531, place_name="Sinop"))
    _, govde = uret(harita)
    assert "hiçbiri görülemiyordu" in govde
    assert "tam olarak görünmü" not in govde


def test_buyuk_ucgen_sahnesi_gecmis_zamanda_anlatir():
    """Hakkari 1992-12-03 03:50: Ay–Mars–Plüton büyük üçgeni.

    Etiket şimdiki zamandaydı ('açı yapıyor'), geçmiş zamanlı anlatıya
    olduğu gibi giriyordu.
    """
    harita = calculate_chart(BirthInput(
        birth_date=date(1992, 12, 3), birth_time=time(3, 50),
        latitude=37.5744, longitude=43.7408, place_name="Hakkari"))
    _, govde = uret(harita)
    assert "kapalı bir devre buldun" in govde
    assert "açı yapıyordu" in govde
    assert "açı yapıyor;" not in govde and "açı yapıyor:" not in govde


def test_yine_baglantisi_anilmamis_cisim_icin_yazilmaz():
    """Kars 1988-03-14 07:20: 'Mars yine oradaydı' deniyordu ama Mars
    önceki sahnede (kâse) hiç anılmamıştı; 'yine' dayanaksız kalıyordu.
    """
    harita = calculate_chart(BirthInput(
        birth_date=date(1988, 3, 14), birth_time=time(7, 20),
        latitude=40.6013, longitude=43.0975, place_name="Kars"))
    _, govde = uret(harita)
    assert "Mars yine oradaydı" not in govde


def test_kapanislar_hava_durumu_iddiasi_kurmaz():
    """Denizli 1994-04-06 18:40 (gündüz): kapanış 'Gökyüzü açıktı ve boştu'
    diyordu; doğum anının havası bilinemez, 'boş' demek de yanlış.
    """
    from app.story.sablon import sozluk
    for havuz in (sozluk.KAPANISLAR, sozluk.KAPANISLAR_GECE,
                  sozluk.KAPANISLAR_BELIRSIZ):
        assert not any("açıktı ve boştu" in k for k in havuz)


def test_yalniz_cisim_daha_once_anildiysa_yolda_rastlanmaz():
    """Kırklareli 1978-09-23 11:25: Satürn kulede anıldıktan sonra 'yolun
    kenarında birine rastladın: Satürn' deniyordu; aynı kişi iki kez
    tanıtılıyordu.
    """
    harita = calculate_chart(BirthInput(
        birth_date=date(1978, 9, 23), birth_time=time(11, 25),
        latitude=41.7333, longitude=27.2167, place_name="Kırklareli"))
    _, govde = uret(harita)
    assert "birine rastladın: Satürn" not in govde
    assert "Satürn'ü daha önce görmüştün" in govde


def test_eksik_element_henuz_kurulmamis_yola_gonderme_yapmaz():
    """'Yol' ancak ilerideki sahnelerde kurulur; eksik element paragrafı
    onu önceden varsaymamalı."""
    _, govde = uret(SAATLI)
    assert "Yolun geri kalanında" not in govde
    assert "baştan sona dolaşıp onu aradın" in govde


def test_kapali_devredeki_cift_yol_sahnesinde_ikinci_kez_anlatilmaz():
    """Hatay 1994-09-01 07:15: en dar açı Mars–Jüpiter üçgeni, 'kapalı devre'
    sahnesinde zaten anlatılıyordu; 'dümdüz yol' aynı çifti yeniden
    buluşturmamalı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1994, 9, 1), birth_time=time(7, 15),
        latitude=36.2, longitude=36.16, place_name="Hatay"))
    _, govde = uret(harita)
    assert "kapalı bir devre buldun: Mars, Jüpiter, Satürn" in govde
    assert "Mars ile Jüpiter" not in govde


def test_yol_sahnesi_omurganin_sectigi_aciyi_anlatir():
    """Rize 1985-04-03 08:30: omurga Merkür–Venüs açısını seçiyor ve bağlantı
    cümlesi Merkür'e gönderme yapıyor; 'dümdüz yol' sahnesi haritanın en dar
    ama omurgada olmayan Neptün–Plüton açısını anlatıp bağı koparmamalı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1985, 4, 3), birth_time=time(8, 30),
        latitude=41.02, longitude=40.52, place_name="Rize"))
    _, govde = uret(harita)
    yol = govde.split("dümdüz bir yol vardı", 1)[1].split("\n\n")[0]
    assert "Merkür" in yol and "Venüs" in yol
    assert "Plüton" not in yol


def test_kapi_sahnesi_agirlik_merkezinden_sonraysa_ilk_durak_denmez():
    """Gaziantep 1983-12-05 21:30: omurga ağırlık merkezi sahnesini kapıdan
    önce koyuyor; 'kapıda değildi' henüz anlatılmamış kapıya, 'İlk durağın'
    ise ikinci sahneye gönderme yapmamalı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1983, 12, 5), birth_time=time(21, 30),
        latitude=37.07, longitude=37.38, place_name="Gaziantep"))
    _, govde = uret(harita)
    assert "ağırlık merkezine vardın; kapıda değildi" not in govde
    assert "İlk durağın" not in govde
    assert "Duraklarından biri de bodrum oldu" in govde
    assert "Bir durağın da" not in govde


def test_gerileyen_cisim_daha_once_anildiysa_bir_de_denmez():
    """Adana 1987-10-30 10:40: Merkür meclis sahnesinde anıldıktan sonra
    'Bir de Merkür vardı' deniyordu; aynı kişi yeni biri gibi geliyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1987, 10, 30), birth_time=time(10, 40),
        latitude=37.0, longitude=35.3213, place_name="Adana"))
    _, govde = uret(harita)
    assert "Bir de Merkür vardı" not in govde
    assert "Merkür ise sen ona yaklaştıkça uzaklaşıyordu" in govde


def test_yol_sahnesi_gerileyen_uc_icin_sabitlik_iddia_etmez():
    """Erzurum 1992-08-11 07:45: yolun ucundaki Neptün gerileyen cisim;
    'iki ucu da yerinden kımıldamadığı' iddiası yanlış olurdu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1992, 8, 11), birth_time=time(7, 45),
        latitude=39.9, longitude=41.27, place_name="Erzurum"))
    _, govde = uret(harita)
    yol = govde.split("dümdüz bir yol vardı", 1)[1].split("\n\n")[0]
    assert "kımıldamadığı" not in yol
    assert "geriye doğru kayıyordu" in yol


def test_yol_sahnesi_sabit_uclar_icin_sabitlik_cumlesi_korunur():
    harita = calculate_chart(BirthInput(
        birth_date=date(1990, 3, 12), birth_time=time(8, 30),
        latitude=36.9, longitude=30.7, place_name="Antalya"))
    _, govde = uret(harita)
    assert "iki ucu da yerinden kımıldamadığı" in govde


def test_yol_sahnesi_iki_uc_da_gerileyense_biri_denmez():
    """Konya 1988-06-09 10:20: yolun iki ucu da (Merkür, Venüs) gerileyen;
    'uçlarından biri' yanlış sayı verirdi."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1988, 6, 9), birth_time=time(10, 20),
        latitude=37.87, longitude=32.48, place_name="Konya"))
    _, govde = uret(harita)
    yol = govde.split("dümdüz bir yol vardı", 1)[1].split("\n\n")[0]
    assert "uçlarından biri" not in yol
    assert "İkisi birlikte geriye doğru kayıyordu" in yol


def test_ufuktaki_cisim_yukselme_suresi_dereceyle_uyumlu():
    """8° yükselmiş cisim için 'birkaç dakika önce' denmez (~32 dk)."""
    from app.story.sablon.gokyuzu import ufuktakiler
    erzurum = calculate_chart(BirthInput(
        birth_date=date(1978, 12, 19), birth_time=time(6, 20),
        latitude=39.9055, longitude=41.2658, place_name="Erzurum"))
    metin = " ".join(o.cumle for o in ufuktakiler(erzurum))
    assert "Merkür doğu ufkunun 4 derece" in metin
    assert "birkaç dakika önce" not in metin
    assert "yaklaşık 17 dakika önce yükselmişti" in metin


def test_gunes_batmissa_acilis_ikindi_demez():
    """30 Kasım 2013 16:40 Bursa: Güneş ufkun altında; 'ikindisi' denmemeli."""
    ch = calculate_chart(BirthInput(
        birth_date=date(2013, 11, 30), birth_time=time(16, 40),
        latitude=40.1826, longitude=29.0669, place_name="Bursa, Türkiye"))
    metin = " ".join(uret(ch))
    assert "ikindisi" not in metin
    assert "30 Kasım 2013 akşamı" in metin


def test_uclu_element_beraberliginde_tek_madde_baskin_denmez():
    """Antalya 1987: ateş 3, toprak 3, su 3 -> 'ışık tarafındaydı' yanlıştı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1987, 3, 14), birth_time=time(6, 30),
        latitude=36.8969, longitude=30.7133, place_name="Antalya"))
    sayilar = sorted(harita.balance.elements.values(), reverse=True)
    assert sayilar[0] == sayilar[1] == sayilar[2]
    metin = uret(harita)[1]
    assert "arasında eşit paylaşılmıştı" in metin
    assert "tarafındaydı" not in metin


def test_ikili_element_beraberliginde_tek_madde_baskin_denmez():
    """Van 2005: ateş 3 = hava 3 -> 'ışık tarafındaydı' yanlıştı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(2005, 12, 25), birth_time=time(12, 0),
        latitude=38.4891, longitude=43.4089, place_name="Van"))
    sayilar = sorted(harita.balance.elements.values(), reverse=True)
    assert sayilar[0] == sayilar[1] > sayilar[2]
    metin = uret(harita)[1]
    assert "arasında eşit paylaşılmıştı" in metin
    assert "tarafındaydı" not in metin


def test_genis_yayilimli_meclis_dar_dilim_denmez():
    """Muğla 1983-11-08 05:50: Güneş–Plüton ~20° ayrı; 'dar dilim' yanlış."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1983, 11, 8), birth_time=time(5, 50),
        latitude=37.2153, longitude=28.3636, place_name="Muğla"))
    metin = uret(harita)[1]
    assert "ağırlık merkezine" in metin
    assert "aynı dar diliminde" not in metin
    assert "en uzak ikisinin arası" in metin


def test_25_dereceyi_asan_meclis_ayni_kusakta_denmez():
    """Eskişehir 2015-09-12 16:30: Güneş–Merkür 33° ayrı; 'aynı kuşağında' abartı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(2015, 9, 12), birth_time=time(16, 30),
        latitude=39.7767, longitude=30.5206, place_name="Eskişehir"))
    metin = uret(harita)[1]
    assert "ağırlık merkezine" in metin
    assert "aynı kuşağında" not in metin
    assert "geniş bir kuşağına yayılmışlardı" in metin


def test_zincir_girisi_yeni_sahnede_anilmayan_cismi_yine_demez():
    """Erzurum 1995-10-03 21:10: 'Merkür yine oradaydı' sonrası sahnede Merkür yok."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1995, 10, 3), birth_time=time(21, 10),
        latitude=39.9, longitude=41.27, place_name="Erzurum"))
    metin = uret(harita)[1]
    assert "Merkür yine oradaydı" not in metin
    assert "Aynı Merkür bir kez daha" not in metin
    assert "Merkür ile tekrar karşılaştın" not in metin


def test_tek_gerileyen_cisim_icin_cogul_fiil_kullanilmaz():
    """Bolu 1984: yalnız Chiron geriydi, 'görünüyorlardı' deniyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1984, 1, 22), birth_time=time(10, 10),
        latitude=40.7396, longitude=31.6061, place_name="Bolu"))
    olgu = next(o for o in topla(harita) if o.anahtar == "gerileyen")
    assert "görünüyordu" in olgu.cumle and "görünüyorlardı" not in olgu.cumle
    cok = calculate_chart(BirthInput(
        birth_date=date(1969, 3, 3), birth_time=time(16, 15),
        latitude=38.6, longitude=27.4, place_name="Manisa"))
    olgu2 = next(o for o in topla(cok) if o.anahtar == "gerileyen")
    assert "görünüyorlardı" in olgu2.cumle


def test_gunes_ufuk_altindayken_meclis_gokyuzunde_birden_denmez():
    """Trabzon 1988-12-24 23:05: Güneş meclisteydi ama gece; 'o gece dördü birden gökyüzünde' yanlıştı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1988, 12, 24), birth_time=time(23, 5),
        latitude=41.0, longitude=39.72, place_name="Trabzon"))
    metin = uret(harita)[1]
    assert "ağırlık merkezine" in metin
    assert "o gece dördü birden" not in metin
    assert "ufkun altında olduğundan" in metin


def test_gece_meclisi_cumlesi_ozneyi_kaybetmez():
    """Hatay 1983-03-28 05:30: 'Haritada öyleydiler; ...: göğün aynı kuşağında duruyordu' öznesizdi."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1983, 3, 28), birth_time=time(5, 30),
        latitude=36.2, longitude=36.16, place_name="Hatay"))
    metin = uret(harita)[1]
    assert "Haritada öyleydiler;" in metin
    assert "yerindeydi: hepsi göğün aynı" in metin


def test_gunes_tutulmasi_gunduz_yerel_kararma_iddia_etmez():
    """Muğla 2010-01-15 14:05: tutulma yalnız geometrik olasılık; 'gündüz karardı' Türkiye'de yanlıştı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(2010, 1, 15), birth_time=time(14, 5),
        latitude=37.2153, longitude=28.3636, place_name="Muğla"))
    metin = uret(harita)[1]
    assert "tutulma mevsimiydi" in metin
    assert "kısa bir süre karardı" not in metin


def test_safak_dogumunda_kapanis_o_gece_demez():
    """Çanakkale 1972-02-09 07:15: Güneş ufkun altında ama sabah; kapanış 'O gece' diyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1972, 2, 9), birth_time=time(7, 15),
        latitude=40.15, longitude=26.41, place_name="Çanakkale"))
    metin = uret(harita)[1]
    assert "O gece" not in metin and "o gece" not in metin
    assert "sabah" in metin


def test_ufuk_cumlesi_yuksek_enlemli_cismi_kurmaz():
    """Van 1969-09-17 04:40: Plüton enlemi ~15°, gerçekte ufkun üstündeydi;
    boylam farkına dayanıp 'henüz doğmamıştı' denmemeli. Güneş kalır."""
    from app.story.sablon.gokyuzu import ufuktakiler
    van = calculate_chart(BirthInput(
        birth_date=date(1969, 9, 17), birth_time=time(4, 40),
        latitude=38.4891, longitude=43.4089, place_name="Van"))
    anahtarlar = {o.ilgili[0] for o in ufuktakiler(van)}
    assert "Pluto" not in anahtarlar
    assert "Sun" in anahtarlar


def test_gomulu_cisim_onceki_sahnede_anildiysa_bir_kisi_daha_denmez():
    """Sivas 1982-04-14 12:30: Merkür kulede 'de oradaydı' diye anılıp sonra 'bir kişi daha' diye tanıtılıyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1982, 4, 14), birth_time=time(12, 30),
        latitude=39.75, longitude=37.02, place_name="Sivas"))
    metin = uret(harita)[1]
    assert "Merkür de oradaydı" in metin
    assert "bir kişi daha vardı ve onu hiç göremedin: Merkür" not in metin


def test_gerileyen_cisim_yalniz_acilista_anildiysa_ise_baglaci_kullanilmaz():
    """Rize 2010-01-29 02:15: Mars yalnız açılışta anıldı, geri sahnesi
    'Mars ise…' diye element paragrafının ardından kopuk başlıyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(2010, 1, 29), birth_time=time(2, 15),
        latitude=41.0201, longitude=40.5234, place_name="Rize"))
    _, govde = uret(harita)
    assert "Mars ise sen ona" not in govde
    assert "Mars, sen ona yaklaştıkça uzaklaşıyordu" in govde


def test_kule_sahnesi_gorunmez_cisim_icin_tam_orada_bulurdun_demez():
    """Giresun 1973-07-30 13:15: yeni ay Güneş'te kayıp; kulede 'onu tam orada bulurdun' çelişiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1973, 7, 30), birth_time=time(13, 15),
        latitude=40.9128, longitude=38.3895, place_name="Giresun"))
    metin = uret(harita)[1]
    assert "Kulede Ay" in metin
    assert "tam orada bulurdun" not in metin
    assert "ışığa karışmıştı; ama haritada o noktanın hemen yanında duruyordu" in metin


def test_bodrum_sahnesi_dip_noktadaki_cisim_icin_gokyuzunde_bulurdun_demez():
    """Van 1971-11-11 23:50: Neptün Dip noktada (ufkun çok altında); 'tam orada bulurdun' yanlıştı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1971, 11, 11), birth_time=time(23, 50),
        latitude=38.4891, longitude=43.4089, place_name="Van"))
    metin = uret(harita)[1]
    assert "Bodrumda Neptün" in metin
    assert "tam orada bulurdun" not in metin
    assert "yerin altındaydı" in metin


def test_kapi_sahnesi_ufkun_altindaki_cisim_icin_gokyuzunde_bulurdun_demez():
    """Sivas 1979-12-02 07:35: Güneş henüz doğmamışken kapıda 'tam orada bulurdun' deniyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1979, 12, 2), birth_time=time(7, 35),
        latitude=39.7477, longitude=37.0179, place_name="Sivas"))
    metin = uret(harita)[1]
    assert "Kapıda Güneş" in metin
    assert "tam orada bulurdun" not in metin
    assert "Henüz doğmamıştı, ufkun altındaydı" in metin


def test_gece_kapanislari_hepsi_gorunmuyordu_belirsizligi_tasimaz():
    """'hepsi görünmüyordu' hem 'hiçbiri' hem 'hepsi değil' diye okunur;
    gece kapanışı bunu net söylemeli."""
    from app.story.sablon import sozluk
    for k in sozluk.KAPANISLAR_GECE:
        assert "hepsi görünmüyordu" not in k
        assert "hiç görünmüyordu" not in k


def test_arka_kapi_sahnesi_batmis_cisim_icin_gokyuzunde_bulurdun_demez():
    """Ordu 1992-12-12 09:05: Ay batmışken arka kapıda 'tam orada bulurdun' deniyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1992, 12, 12), birth_time=time(9, 5),
        latitude=40.9839, longitude=37.8764, place_name="Ordu"))
    metin = uret(harita)[1]
    assert "Arka kapıda Ay" in metin
    assert "tam orada bulurdun" not in metin
    assert "Batmıştı, ufkun altındaydı" in metin


def test_gece_gorunmeyen_cisim_isik_icinde_kaybolmus_demez():
    """Gaziantep 1969-07-20 20:17: Güneş ufkun altında, Merkür Güneş'e 2°.

    'Işığın içinde kaybolmuştu' gece anlamsızdı; gece varyantı kullanılmalı.
    """
    harita = calculate_chart(BirthInput(
        birth_date=date(1969, 7, 20), birth_time=time(20, 17),
        latitude=37.0662, longitude=37.3833, place_name="Gaziantep"))
    assert harita.body("Sun").house < 7
    metin = uret(harita)[1]
    assert "ışığın içinde kaybolmuştu" not in metin
    assert "Güneş'le birlikte doğup batıyordu" in metin


def test_gunduz_kapanislari_gun_isigi_hepsini_ortmustu_demez():
    """Gündüz de bazı cisimler ufkun altında olabilir (Van 1996: Jüpiter,
    Satürn 1-3. evde); 'gün ışığı hepsini örttü' yanlış olurdu."""
    from app.story.sablon import sozluk
    for k in sozluk.KAPANISLAR:
        assert "hepsini" not in k
        assert "hiçbiri görünmüyordu" not in k
    assert any("ufkun altındaydı" in k for k in sozluk.KAPANISLAR)


def test_arka_kapi_ufuk_cizgisindeki_cisim_icin_sifir_derece_ötede_demez():
    """Çorum 1966-01-06 18:30: Mars batı ufkunda (0,0°); 'yalnızca 0,0 derece ötede' deniyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1966, 1, 6), birth_time=time(18, 30),
        latitude=40.5506, longitude=34.9556, place_name="Çorum"))
    metin = uret(harita)[1]
    assert "0,0 derece" not in metin
    assert "tam batı ufkunun çizgisinde" in metin


def test_gece_gomulu_cisim_isik_onu_yutmustu_demez():
    """Muğla 2008-07-27 22:30: Güneş ufkun altında, Merkür Güneş'e 2°;
    'ışık onu yutmuştu' gece anlamsızdı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(2008, 7, 27), birth_time=time(22, 30),
        latitude=37.2153, longitude=28.3636, place_name="Muğla"))
    assert harita.body("Sun").house < 7
    metin = uret(harita)[1]
    assert "ışık onu yutmuştu" not in metin
    assert "Ülkede bir kişi daha vardı" in metin


def test_aksam_dogumunda_kapanis_gece_demez():
    """Rize, 30.08.1978 19:40: açılış 'akşamı' diyor, kapanış 'o gece' demez."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1978, 8, 30), birth_time=time(19, 40),
        latitude=41.0201, longitude=40.5234, place_name="Rize"))
    assert harita.body("Sun").house < 7
    _, govde = uret(harita)
    assert "akşamı" in govde
    assert "o gece" not in govde.lower() and "gece vardı" not in govde


def test_kapi_sahnesi_iki_cismi_adiyla_anar_belirsiz_ikisi_demez():
    """Samsun 1994-12-25 11:25: kule + arka kapı; 'ikisini aynı bakışta
    göremezdin' hangi iki kişi olduğunu belirsiz bırakıyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1994, 12, 25), birth_time=time(11, 25),
        latitude=41.2867, longitude=36.33, place_name="Samsun"))
    metin = uret(harita)[1]
    assert "ikisini aynı bakışta" not in metin
    assert "Güneş ile Ay tek bir bakışa sığmazdı" in metin


def test_bodrum_sahnesi_dipten_uzak_cisim_icin_tam_oradaydi_demez():
    """Trabzon 1996-09-03 14:05: Satürn dipten 3,9 derece ötede; 'yalnızca 3,9 derece ötede' ile 'tam oradaydı' çelişiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1996, 9, 3), birth_time=time(14, 5),
        latitude=41.0027, longitude=39.7168, place_name="Trabzon"))
    metin = uret(harita)[1]
    assert "Bodrumda Satürn" in metin
    assert "yerin altındaydı" in metin
    assert "haritada tam oradaydı" not in metin
    assert "o noktanın çevresinde duruyordu" in metin


def test_kapi_ve_arka_kapi_sahnesi_ufuktan_uzak_cisim_icin_tam_oradaydi_demez():
    """Mersin 1999-05-30 05:05 (Güneş ufuktan 6,9°) ve Aydın 2005-02-27 13:35 (Mars 1,6°)."""
    mersin = calculate_chart(BirthInput(
        birth_date=date(1999, 5, 30), birth_time=time(5, 5),
        latitude=36.8, longitude=34.6333, place_name="Mersin"))
    metin = uret(mersin)[1]
    assert "Henüz doğmamıştı, ufkun altındaydı" in metin
    assert "haritada tam oradaydı" not in metin
    assert "ufka yakın bir noktada duruyordu" in metin
    aydin = calculate_chart(BirthInput(
        birth_date=date(2005, 2, 27), birth_time=time(13, 35),
        latitude=37.8444, longitude=27.8458, place_name="Aydın"))
    metin = uret(aydin)[1]
    assert "Batmıştı, ufkun altındaydı" in metin
    assert "haritada tam oradaydı" not in metin
    assert "hemen yanında duruyordu" in metin


def test_isiga_karisan_cisim_icin_uzaklik_sonrasi_tam_oradaydi_demez():
    """Muğla 1978-11-02 18:25: Venüs batı ufkundan 1,2° ötede ve ışığa karışmış; 'tam oradaydı' çelişiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1978, 11, 2), birth_time=time(18, 25),
        latitude=37.2153, longitude=28.3636, place_name="Muğla"))
    metin = uret(harita)[1]
    assert "ışığa karışmıştı" in metin
    assert "haritada tam oradaydı" not in metin
    assert "ışığa karışmıştı; ama haritada o noktanın hemen yanında duruyordu" in metin


def test_arka_kapi_ufka_yakin_batmis_cisim_icin_coktan_demez():
    """Erzurum 1988-03-21 10:10: Satürn batı ufkundan 1,5° ötede; 'Çoktan batmıştı' bu yakınlıkla çelişiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1988, 3, 21), birth_time=time(10, 10),
        latitude=39.9055, longitude=41.2658, place_name="Erzurum"))
    metin = uret(harita)[1]
    assert "Çoktan batmıştı" not in metin
    assert "Batmıştı, ufkun altındaydı" in metin


def test_kule_sahnesinde_tepeden_uzak_cisim_icin_tam_orada_bulurdun_demez():
    """Edirne 2010-01-28 03:50: Satürn tepeden 3,1° ötede; 'tam orada bulurdun' çelişiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(2010, 1, 28), birth_time=time(3, 50),
        latitude=41.6771, longitude=26.5557, place_name="Edirne"))
    metin = uret(harita)[1]
    assert "yalnızca 3,1 derece ötede" in metin
    assert "tam orada bulurdun" not in metin
    assert "o noktanın çevresinde bulurdun" in metin
    assert "hemen yanında bulurdun" not in metin


def test_kapi_sahnesinde_ufuktan_6_derece_uzak_cisim_icin_hemen_yaninda_bulurdun_demez():
    """Sivas 1982-09-12 06:45: Güneş ufuktan 6,2° ötede; 'hemen yanında bulurdun' abartıydı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1982, 9, 12), birth_time=time(6, 45),
        latitude=39.7477, longitude=37.0179, place_name="Sivas"))
    metin = uret(harita)[1]
    assert "ufkundan yalnızca 6,2 derece ötede" in metin
    assert "hemen yanında bulurdun" not in metin
    assert "çevresinde bulurdun" in metin


def test_kapi_sahnesinde_ufuktan_7_derece_uzak_cisim_icin_hemen_yaninda_demez():
    """Trabzon 1992-09-09 05:20: Güneş doğu ufkundan 7,9° ötede; 'hemen yanında' abartıydı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1992, 9, 9), birth_time=time(5, 20),
        latitude=41.0015, longitude=39.7178, place_name="Trabzon"))
    metin = uret(harita)[1]
    assert "doğu ufkundan yalnızca 7,9 derece ötede" in metin
    assert "ufka yakın bir noktada duruyordu" in metin


def test_kis_ikindisi_gunes_batmissa_her_yerde_ayni_vakit_denir():
    """Mardin, 27.02.1999 17:45: açılış 'akşamı' diyorsa 'o gece' denmemeli."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1999, 2, 27), birth_time=time(17, 45),
        latitude=37.3212, longitude=40.7245, place_name="Mardin"))
    _, govde = uret(harita)
    assert "27 Şubat 1999 akşamı" in govde
    assert "o gece" not in govde.lower()


def test_yalniz_cisim_mecliste_anildiysa_geri_kalanla_bagi_yoktu_denmez():
    """Erzurum 1968-03-21 06:05: Satürn Güneş/Merkür/Venüs ile aynı mecliste
    anılıyor, sonra 'ülkenin geri kalanıyla hiçbir bağı yoktu' deniyordu
    (çelişki); yalnızca açı bağı olmadığı söylenmeli."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1968, 3, 21), birth_time=time(6, 5),
        latitude=39.9, longitude=41.27, place_name="Erzurum"))
    _, govde = uret(harita)
    assert "geri kalanıyla hiçbir bağı yoktu" not in govde.split(
        "daha önce görmüştün")[-1][:60]
    assert "Satürn'ü daha önce görmüştün; ama kimseyle açı kurmuyordu" in govde


def test_en_yakin_gezegen_uzakligi_turkce_ondalik_virgulle_yazilir():
    _, govde = uret(SAATLI)
    m = re.search(r"(\d+)([.,])(\d+) astronomi birimi", govde)
    assert m, govde
    assert m.group(2) == ","


def test_gece_meclisinde_gunesten_uzak_uyeler_seçilemezlerdi_denmez():
    """Kars 1991-09-30 18:50: Güneş/Mars/Plüton meclisinde Mars ve Plüton Güneş'ten
    ~40° uzak; 'Güneş battığı için seçilemezlerdi' demek yanlıştı, yalnız Güneş aranamaz."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1991, 9, 30), birth_time=time(18, 50),
        latitude=40.6, longitude=43.1, place_name="Kars"))
    govde = uret(harita)[1]
    assert "Güneş ufkun altında olduğundan onu gökte bulamazdın" in govde
    assert "seçilemezlerdi" not in govde


def test_kare_acisi_icin_dumduz_yol_denmez():
    """Rize 1985-03-08 07:10: en dar açı Ay–Neptün karesi (90°); 'dümdüz yol'
    ve 'yürümek kolaydı' dik açıyla çelişir, kavşak imgesi kullanılmalı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1985, 3, 8), birth_time=time(7, 10),
        latitude=41.02, longitude=40.52, place_name="Rize"))
    _, govde = uret(harita)
    assert "dümdüz bir yol" not in govde
    assert "dik açıyla kesişiyordu" in govde
    assert "yürümek kolaydı" not in govde


def test_yalniz_neptun_gecmis_zamanla_anlatilir():
    """Gaziantep 2001-11-22 00:30: Neptün yolun kenarında yalnız; anlatı geçmiş
    zamanda akarken 'emin olamaz' (geniş zaman) kip uyumsuzluğu yaratıyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(2001, 11, 22), birth_time=time(0, 30),
        latitude=37.07, longitude=37.38, place_name="Gaziantep"))
    _, govde = uret(harita)
    assert "emin olamazdı" in govde
    assert "emin olamaz." not in govde


def test_bodrum_sahnesinde_dipten_3_derece_uzak_cisim_icin_hemen_yaninda_demez():
    """Malatya 1966-12-01 14:00: Ay dipten 3,5° ötede; 'hemen yanında duruyordu' abartıydı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1966, 12, 1), birth_time=time(14, 0),
        latitude=38.3552, longitude=38.3095, place_name="Malatya"))
    metin = uret(harita)[1]
    assert "dibinden yalnızca 3,5 derece ötede" in metin
    assert "ama haritada o noktanın çevresinde duruyordu" in metin
    assert "ama haritada o noktanın hemen yanında duruyordu" not in metin


def test_yalniz_cisim_cumlesi_gecmis_zamanda():
    """Anlatı geçmiş zamanlı; 'yalnızken' huyları da -dı/-di ile bitmeli."""
    from app.story.sablon.sozluk import KARAKTERLER

    for ad, k in KARAKTERLER.items():
        assert k.yalnizken.endswith(("dı", "di", "du", "dü", "tı", "ti", "tu", "tü")), (ad, k.yalnizken)


def test_gunduz_arka_kapida_gezegen_icin_gokte_bulurdun_demez():
    """Bolu 1969-02-25 10:10: Mars batı ufkunda ama gündüz; kapanış 'hiçbiri seçilemiyordu' derken 'tam orada bulurdun' çelişiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1969, 2, 25), birth_time=time(10, 10),
        latitude=40.7358, longitude=31.6061, place_name="Bolu"))
    metin = uret(harita)[1]
    assert "tam orada bulurdun" not in metin
    assert "Gün ışığında onu seçemezdin; ama haritada o noktada duruyordu" in metin


def test_gunduz_kulede_venus_icin_gokte_bulurdun_demez():
    """Çanakkale 1999-06-14 16:35: Venüs tepede ama gündüz; kapanış 'hiçbiri seçilemiyordu' derken 'bulurdun' çelişiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1999, 6, 14), birth_time=time(16, 35),
        latitude=40.1553, longitude=26.4142, place_name="Çanakkale"))
    metin = uret(harita)[1]
    assert "gökyüzüne bakabilseydin" not in metin
    assert "Gün ışığında onu seçemezdin" in metin


def test_ayni_noktada_ama_uzak_ikinci_cisim_icin_birkac_adim_otede_demez():
    """Edirne 1995-08-30 18:55: Jüpiter ile Plüton Tepe'ye yakın ama 8,7° arayla; 'birkaç adım ötede' yanlıştı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1995, 8, 30), birth_time=time(18, 55),
        latitude=41.6771, longitude=26.5557, place_name="Edirne"))
    metin = uret(harita)[1]
    assert "Plüton" in metin
    assert "birkaç adım ötede" not in metin
    assert "arasında epey yol vardı" in metin


def test_bes_sekiz_derece_uzak_ikinci_cisim_icin_tek_bakisa_sigmazdi_demez():
    """Afyonkarahisar 1996-05-09 17:45: Neptün–Uranüs 6,9° arayla; 'tek bir bakışa sığmazdı' abartıydı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1996, 5, 9), birth_time=time(17, 45),
        latitude=38.7507, longitude=30.5567, place_name="Afyonkarahisar"))
    metin = uret(harita)[1]
    assert "aynı kapının yakınındaydı" in metin
    assert "tek bir bakışa sığmazdı" not in metin
    assert "güçlükle sığardı" in metin


def test_gece_birden_cok_gorunmez_cisim_icin_o_kadar_yakindi_ki_demez():
    """Güneş ufkun altındayken asıl neden gece değil, Güneş'le doğup batmaları."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1992, 1, 29), birth_time=time(17, 25),
        latitude=37.2153, longitude=28.3636, place_name="Muğla"))
    olgular = [o for o in topla(harita, en_fazla=12) if o.anahtar == "gorunmezler"]
    assert olgular
    cumle = olgular[0].cumle if hasattr(olgular[0], "cumle") else str(olgular[0])
    assert "birlikte doğup" in cumle
    assert "hiçbiri görülemiyordu" not in cumle


def test_gerileyen_cisim_cumlesi_gecmis_zamanda_ve_tekrarsiz():
    """Anlatı geçmiş zamanda; 'gerilerken' ifadeleri geniş zamanda kalmamalı."""
    from app.story.sablon.sozluk import KARAKTERLER
    for k in KARAKTERLER.values():
        if not k.gerilerken:
            continue
        assert "ileriye dönüktür" not in k.gerilerken
        son = k.gerilerken.split()[-1]
        assert son.endswith(("di", "dı", "du", "dü")), (k.unvan, son)


def test_safak_dogumunda_meclis_sahnesi_o_gece_demez():
    """Konya 1962-08-02 05:30: Güneş ufkun altında ama saat sabah; meclis
    sahnesi 'o gece üçü birden' derken kapanış 'o sabah' diyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1962, 8, 2), birth_time=time(5, 30),
        latitude=37.87, longitude=32.48, place_name="Konya"))
    metin = uret(harita)[1]
    assert "o gece" not in metin and "O gece" not in metin
    assert "o sabah üçü birden" in metin


def test_uzak_iki_kapi_cismi_icin_ayiramadin_denmez():
    """Mardin 1987-02-08 12:00: Ay ile Satürn 'tek bir bakışa sığmazdı' derken
    'hangisinin yol gösterdiğini ayıramadın' çelişiyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1987, 2, 8), birth_time=time(12, 0),
        latitude=37.3212, longitude=40.7245, place_name="Mardin"))
    metin = uret(harita)[1]
    assert "Ay ile Satürn tek bir bakışa sığmazdı" in metin
    assert "ayıramadın" not in metin
    assert "birine yürüdün, ötekini omzunun üzerinden gördün" in metin


def test_tam_cizgide_ifadesi_tepe_ve_dip_icin_bozuk_ek_uretmez():
    from app.story.sablon.motor import _ufuk_uzaklik_ifadesi as f
    assert f("gökyüzünün en tepesinden", "0,0 derece") == \
        ", tam gökyüzünün en tepesinde"
    assert f("gökyüzünün en dibinden", "0,0 derece") == \
        ", tam gökyüzünün en dibinde"
    assert f("batı ufkundan", "0,0 derece") == ", tam batı ufkunun çizgisinde"
    assert f("batı ufkundan", "1,2 derece") == ", batı ufkundan yalnızca 1,2 derece ötede"


def test_dolunaydan_yeni_gecen_ay_inceliyordu_denmez():
    """Gaziantep 2008-05-21: Ay dolunayı yeni geçmişti (faz ~197°); 'her gece
    biraz daha inceliyordu' (hilal imgesi) yanlıştı."""
    harita = calculate_chart(BirthInput(
        birth_date=date(2008, 5, 21), birth_time=time(17, 55),
        latitude=37.0662, longitude=37.3833, place_name="Gaziantep"))
    _, govde = uret(harita)
    assert "dolunaydan yeni uzaklaşmıştı" in govde
    assert "inceliyordu" not in govde


def test_yaz_safagi_03_04_arasi_gece_denmez():
    """Rize, 21.06.1991 04:40: Güneş 10 dk sonra doğacak (1. ev).

    Açılış 'gecesi', meclis 'o gece', kapanış 'gece vardı' diyordu.
    """
    safak = calculate_chart(BirthInput(
        birth_date=date(1991, 6, 21), birth_time=time(4, 40),
        latitude=41.0201, longitude=40.5234, place_name="Rize"))
    assert safak.body("Sun").house == 1
    _, govde = uret(safak)
    assert "gecesi, Rize" not in govde
    assert "o gece" not in govde.lower()
    assert "gece vardı" not in govde
    assert "sabahı, Rize" in govde


@pytest.mark.parametrize("eksik,beklenen", [
    ("Hava", "Havası Olmayan Ülke"),
    ("Toprak", "Toprağı Olmayan Ülke"),
    ("Ateş", "Ateşi Olmayan Ülke"),
    ("Su", "Suyu Olmayan Ülke"),
])
def test_eksik_element_basligi_iyelikli_kalip_kullanir(eksik, beklenen):
    """'Havayı olmayan ülke' bozuk Türkçeydi; doğrusu 'Havası olmayan ülke'."""
    from types import SimpleNamespace
    from app.story.sablon.motor import _baslik

    b = SimpleNamespace(
        chart=SimpleNamespace(
            balance=SimpleNamespace(missing_elements=[eksik])),
        imzalar={}, gunduz=True)
    assert _baslik(b) == beklenen


def test_kavusumda_yolun_iki_ucu_denmez():
    """Kavuşumda iki cisim aynı noktadadır; 'yolun iki ucu' çelişirdi.

    Kastamonu 1979-02-26 06:05: Ay–Mars kavuşumu 'yan yana oturuyordu' deyip
    sonra 'yolun iki ucu da yerinden kımıldamadığı için' diyordu.
    """
    h = calculate_chart(BirthInput(
        birth_date=date(1979, 2, 26), birth_time=time(6, 5),
        latitude=41.3887, longitude=33.7827, place_name="Kastamonu"))
    _, govde = uret(h)
    assert "yan yana oturuyordu" in govde
    assert "Yolun iki ucu" not in govde
    assert "İkisi de yerinden kımıldamadığı için" in govde


def test_yaz_tanyerinde_gunes_ufkun_ustundeyse_acilis_gecesi_demez():
    """Rize 1972-06-19 04:40: Güneş 12. evde (ufkun üstünde); açılış 'gecesi'
    derken kapanış 'gündüzdü' diyordu."""
    harita = calculate_chart(BirthInput(
        birth_date=date(1972, 6, 19), birth_time=time(4, 40),
        latitude=41.02, longitude=40.52, place_name="Rize"))
    metin = uret(harita)[1]
    assert "Haziran 1972 gecesi" not in metin
    assert "Haziran 1972 sabahı" in metin
