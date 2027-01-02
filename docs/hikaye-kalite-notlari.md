# Hikâye kalite notları

Şablon motoru (`--sablon`) için günlük inceleme kaydı. Aynı haritayı tekrar deneme.

## 24 Ekim 2026

Denenen haritalar (tarih saat il):
- 1980-07-15 13:30 Mersin
- 2001-01-19 02:15 Sivas
- 1994-04-06 18:40 Denizli

Bulgu: Gündüz kapanışı "Gökyüzü açıktı ve boştu" hava durumu iddiası kuruyordu
(19 ve 21 Ekim'de de not edilmişti) ve gündüz için "boş" yanlış. Düzeltme:
`KAPANISLAR[0]` artık "Gün ışığı hepsini örtmüştü" diyor. Test:
`test_kapanislar_hava_durumu_iddiasi_kurmaz`.

Açık gözlemler:
- Sivas 2001: Ay ufkun altındayken "Kapıda Ay da vardı" denirken Ay'ın henüz
  doğmadığı açılışta söylenmişti; ikisi birbirine çarpmıyor ama sahne "ikisini
  aynı bakışta göremezdin" ile çelişmeyecek şekilde kalıyor.
- Sivas/Denizli: "Ülkeden geçen dümdüz bir yol" sahnesi iki hikayede aynı
  iskeleti taşıyor (orb 0.4 "yarım dereceden azdı").
- Mersin: "Mars ... Geldiği yerde kimseyi bulamaz" geniş zaman, anlatı geçmişte.

## 23 Ekim 2026

Denenen haritalar (tarih saat il):
- 1988-03-14 07:20 Kars
- 1999-08-11 11:05 Rize
- 1976-11-02 22:10 Edirne
- 2010-05-27 16:40 Antalya (genç ton)

Bulgu: Kars'ta "Mars yine oradaydı" cümlesi geliyordu ama Mars önceki sahnede
(kâse) hiç anılmamıştı; zincir bağlantısı dayanaksızdı.
Düzeltme: `motor.uret` "yine/tekrar" girişini yalnızca cisim önceki sahnenin
metninde geçiyorsa ekliyor. Test: `test_yine_baglantisi_anilmamis_cisim_icin_yazilmaz`.

Açık gözlemler:
- "Gökyüzünde Plüton gerileme hareketindeydi: ... görünüyorlardı" — tek cisimde
  çoğul fiil.
- Gündüz haritalarında (Rize 11:05, Antalya 16:40) kapanış "Gökyüzü açıktı ve
  boştu" diyor; Güneş yukarıdayken boş demek tuhaf.
- Edirne: "Merkür, Uranüs ile Mars Güneş'e o kadar yakındı" — virgül/ile karışık
  sayım okunuşu bulandırıyor.
- Antalya T-kare: Güneş–Neptün karesi üstteki açı listesinde görünmüyor, sahne
  Neptün'ün "ikisiyle birden" çekiştiğini söylüyor; orb eşiği doğrulanmalı.

## 21 Ekim 2026

Denenen haritalar (tarih saat il):
- 1982-11-11 08:25 Sinop
- 1977-04-23 12:50 Adana
- 2019-07-07 20:10 Hatay (çocuk tonu)
- 1950-12-01 04:40 Çorum
- 1993-03-30 15:35 Tekirdağ

Bulgu: Sinop 1982'de birden çok cisim Güneş'in ışığında kaybolduğunda cümle
"Haritada tam olarak oradaydılar ve gökyüzünde tam olarak görünmüyorlardı"
diye bitiyordu (19 Ekim'de Samsun'da da görülen yapay kalıp). Düzeltme:
`gokyuzu.gorunmeyenler` artık "Haritada yerlerinde duruyorlardı; gökyüzünde ise
hiçbiri seçilemiyordu" yazar. Test: `test_gorunmeyen_cisimler_bozuk_kalibi_kullanmaz`.

Açık gözlemler:
- Sinop 1982: gökyüzünün 258 derecelik kısmı boşken "Ülkenin bir yarısında
  kimse yoktu" deniyor; boşluk yarıdan çok büyükse "yarısında" yanlış.
- Kapanış "Gökyüzü açıktı ve boştu" (sözlük.py) hava durumu iddiası; Sinop ve
  Tekirdağ'da yine çıktı.
- "Ay ile Plüton hiç buluşmadılar" (Hatay, Ay–Plüton üçgen) ile "ikisinin
  arasından geçtin" gibi kapı/yol kalıpları üç hikayede de aynı iskeleti taşıyor.
- Çorum 1950: Ay–Plüton kavuşumu hem yol bölümünde hem kapıda (Ay Tepe'de)
  tekrar anlatılıyor.

## 20 Ekim 2026

Denenen haritalar (tarih saat il):
- 1991-05-27 10:35 Trabzon
- 1965-09-14 19:50 Konya
- 2012-03-02 05:15 Mardin
- 1989-01-08 21:40 Bursa
- 2004-08-19 15:05 Malatya

Bulgu: Malatya 2004'te Ay Tepe'de, Plüton Yükselen'deydi; metin "Plüton da
oradaydı, birkaç adım ötede" diyordu (Konya 1965'te Ay Yükselen, Venüs Batan:
aynı hata). Düzeltme: `bolum_kapi`, ikinci cisim başka açısal noktadaysa
"Yalnız değildi. Kapıda Plüton da vardı; ikisini aynı bakışta göremezdin"
yazar. Test: `test_farkli_acisal_noktalardaki_ikinci_cisim_orada_denmez`.

Açık gözlemler:
- Konya 1965: Ay "doğu ufkunun 2 derece üstünde" (olgusal bölüm) ile "1,5
  derece ötede" (kapı bölümü) farklı yuvarlanıyor.
- Malatya 2004: Merkür toplantının üyesi, sonra "Bir de Merkür vardı" ve
  "Merkür ile tekrar karşılaştın" ile üç kez geçiyor (retro sahnesi toplantıya
  bakmıyor).
- Bursa 1989: hikâye çok kısa (188 kelime), yalnızca meclis + kapanış.

## 19 Ekim 2026

Denenen haritalar (tarih saat il):
- 1983-04-09 14:20 Kayseri
- 2008-12-25 22:05 Samsun
- 1972-06-17 07:40 Diyarbakır
- 1996-10-03 17:15 Eskişehir
- 1958-02-28 01:30 Aydın

Bulgu: Diyarbakır 1972'de Venüs önce toplantının (Güneş, Merkür, Venüs, Satürn)
üyesi olarak, sonra "Ülkede bir kişi daha vardı ve onu hiç göremedin: Venüs"
diye geçiyordu (tekrar + çelişki). Düzeltme: `bolum_gomulu`, cisim meclis
üyesiyse bölümü yazmaz. Test: `test_toplantidaki_cisim_gomulu_kisi_olarak_ikinci_kez_anilmaz`.

Açık gözlemler:
- Samsun 2008: "Yolun burasında Jüpiter ile tekrar karşılaştın" — Jüpiter
  metinde daha önce anılmamıştı (zincir girişi yalnızca omurga ortaklığına bakıyor).
- Samsun 2008: "Haritada tam olarak oradaydılar ve gökyüzünde tam olarak
  görünmüyorlardı" kalıbı yapay.
- Eskişehir 1996 (17:15, Ekim): "Gökyüzü açıktı ve boştu" kapanışı gündüz için
  belirsiz bir iddia (hava durumu uydurma).

## 18 Ekim 2026

Denenen haritalar (tarih saat il):
- 1999-12-31 00:10 Antalya
- 1975-05-05 12:00 Van
- 2015-02-14 16:50 Gaziantep
- 1968-08-22 03:30 Erzurum

Bulgu: Erzurum 1968'de Merkür–Jüpiter kavuşumu "Biri Başak burcunun 12.
derecesinde, öteki Başak burcunun 12. derecesinde duruyordu" diyordu (aynı burç
ve derece iki kez). Düzeltme: `motor._iki_konum`; aynı burçta "İkisi de Başak
burcunun 12. derecesinde", farklı derecede "İkisi de X burcundaydı: biri a.,
öteki b. derecesinde". Test: `test_ayni_burctaki_kavusum_tekrarlanan_konum_yazmaz`.

Açık gözlem: "Tam açıdan sapma yarım dereceden azdı" kalıbı 0.05° ile 0.49° için
aynı; çok dar açıda (örn. <0.1°) daha çarpıcı bir ifade seçilebilir.

## 17 Ekim 2026

Denenen haritalar (tarih saat il):
- 1987-03-14 06:20 Rize
- 1994-11-02 23:45 Kars
- 2001-07-21 13:10 Muğla
- 1979-01-30 04:05 Sivas (üretildi, okunmadı)
- 2010-09-09 18:30 Edirne (üretildi, okunmadı)

Bulgu: Kars 23:45 (Güneş 3. evde, ufkun altında) hikâyesi "o sabah dördü birden",
"Kars üstünde gündüzdü ve hiçbiri görünmüyordu" ve "gündüz kısa bir süre karardı"
diyordu. Gece doğanlar için astronomik olarak yanlış. Ayrıca "Sabah onu
gökyüzünde görebilseydin" ifadesi her saat için sabit "sabah" varsayıyordu.

Düzeltme: `Baglam.gunduz` (Güneş 7-12. evde mi; saat yoksa None) ve `Baglam.an`
eklendi. Kapanışlar gündüz/gece/belirsiz olarak üç havuza ayrıldı, başlık
yedeği ve tutulma sahnesi de buna bağlandı. Testler: `test_sablon.py` sonu.

Açık gözlemler (sonraki günler):
- Tutulma sahnesi "Ay Güneş'in önünden geçti" diyor ama desen yalnızca ±12°
  yeniay + düğüm yakınlığına bakıyor; gerçek tutulma anı saatlerce kayabilir.
- "Muğla 2001" hikâyesinde Jüpiter üç kişilik toplantıdan sonra tekrar anılıyor
  (zincir girişi var ama "Jüpiter yine oradaydı" ardından Merkür'ün gelmesi kopuk).

## 22 Ekim 2026

Denenen haritalar (tarih saat il):
- 1985-06-18 14:30 Şanlıurfa
- 1970-10-29 09:15 Ordu
- 2005-02-08 20:45 Balıkesir
- 1992-12-03 03:50 Hakkari

Bulgu: Hakkari 1992'de büyük üçgen sahnesi "Ay, Mars, Plüton birbirine üçgen
açı yapıyor" diyordu; geçmiş zamanlı anlatıda şimdiki zaman kopukluğu.
Düzeltme: `motor.bolum_ucgen` etiketi "açı yapıyordu"ya çeviriyor. Test:
`test_buyuk_ucgen_sahnesi_gecmis_zamanda_anlatir`.

Açık gözlemler:
- Meclis sahnesi "göğün aynı dar diliminde" diyor ama Hakkari'de Venüs–Satürn
  arası ~20° (dar değil); sıkılık eşiği gözden geçirilmeli.
- "gökyüzündekilerin hepsi görünmüyordu" (gece sahnesi) belirsiz okunuyor.

## LLM kıyası — 17 Ekim 2026 (elle, bir kerelik)

Harita: 2003-07-03 09:00 Denizli, ad "Elif". Aynı haritadan hem `--sablon`
hem gerçek Gemini (`gemini-3.5-flash`, ücretsiz katman) hikâyesi üretildi.

- **Şablon:** 339 kelime, tam, "Topraksız Ülke" metaforuyla kurulu bir
  anlatı (omurga zinciri, kapanış, vb). Tamamlandı.
- **Gemini:** 109 kelime, **yarım cümlede kesildi**, gerçek bir hikâye
  kurmadı — haritadaki konumları düz liste gibi art arda saydı ("Güneş
  Yengeç burcunun 10.9 derecesinde, Ay Aslan burcunun...").
- **İlk sonuç (YANLIŞ ÇIKTI, bkz. düzeltme aşağıda):** Tek örnekten "şablon
  LLM'den iyi" sonucuna varıldı. Bu hatalıydı — tek örnekle model kalitesi
  hakkında hüküm verilemez, model rastgeleliği var.
- **Yan bulgu (düzeltildi, commit 3b073e1):** `config.py`'deki varsayılan
  Gemini modeli (`gemini-3-flash`) artık mevcut değildi, `gemini-3.5-flash`
  ile değiştirildi.

### Düzeltme ve ikinci tur (aynı gün, 17 Ekim 2026)

İlk denemenin yarım kesilme sebebi ham httpx isteğiyle teşhis edildi:
`finishReason` ve `usageMetadata` doğrudan okundu. İkinci çağrı (AYNI
harita, AYNI prompt) `finishReason: STOP` ile TAM, 1000+ kelimelik,
"ANLATI OMURGASI" zincirini doğru kullanan, gerçek dereceleri dokuyan
düzgün bir masal üretti. Yani ilk kesilme model rastgeleliğiydi (Gemini
3.5 "düşünme" modunda ~5000-6000 `thoughtsTokenCount` harcıyor ama bu
görünmez token bütçesi değil, `candidatesTokenCount` ayrı sayılıyor —
sistemik bir token-limiti sorunu yoktu).

Gerçek, tekrarlanabilir zayıflık: model "BİRİNCİ HAREKET" (gerçek
gökyüzü) bölümünde 12 gök cisminin TAMAMINI yazıyla hecelenmiş
derece/dakikayla ("Aslan burcunun on dokuz derece beşinci dakikası")
tek tek sayıyordu — şablon motorunun aksine seçici değildi, veri
dökümü gibi okunuyordu.

**Düzeltme (prompt sürüm 3.3.0, commit sonrası):** `SYSTEM_PROMPT`'a
"SEÇİCİ OL" talimatı eklendi: ilk hareket yalnızca omurga duraklarından
2-3'ünü ve Yükselen'i anıp 3-4 cümleyi geçmesin. İkinci bir haritayla
(Trabzon, 1991-11-20) test edildi: açılış artık 12 değil 4 gök cismiyle
sınırlı — iyileşme var ama tam hedefe ulaşmadı (hâlâ "nokta dört
derecesi" gibi hecelenmiş ondalık kullanıyor). Sonraki günlerde daha
fazla örnekle izlenmeli.

**Güncel sonuç:** Gerçek LLM (doğru promptla) şablon motoruna kıyasla
rakip, hatta bazı yönlerden (gerçek dil akıcılığı, çeşitlilik) daha
güçlü olabilir. Kesin hüküm için daha fazla örnek gerekir; bulut
rutinine anahtar eklenemediği için bu örnekleme şimdilik elle
sürdürülmeli.
- **Not:** Bulut rutinine API anahtarı secret olarak eklenemiyor
  ("trigger configs are persisted and replayed on every fire" - RemoteTrigger
  API'si bunu açıkça reddediyor). Yani bu kıyas otomatikleşmedi, kullanıcı
  isterse elle tekrarlayabilir (`LLM_SAGLAYICI=gemini GEMINI_API_KEY=... 
  STORY_MODEL=gemini-3.5-flash python backend/tools/cli.py ...`).

## 25 Ekim 2026

Denenen haritalar (tarih saat il):
- 1978-09-23 11:25 Kırklareli
- 2000-04-14 21:55 Giresun
- 1963-01-07 06:45 Niğde

Bulgu: Kırklareli'de Satürn önce kulede anılıyor, sonra yalnız-cisim sahnesi
"Yolun kenarında birine rastladın: Satürn" diyerek aynı kişiyi ikinci kez
tanıtıyordu. Düzeltme: `Baglam.onceki_metin` eklendi; `bolum_yalniz` cisim
önceden anıldıysa "Satürn'ü daha önce görmüştün; ama…" diyor. Test:
`test_yalniz_cisim_daha_once_anildiysa_yolda_rastlanmaz`.

Açık gözlemler:
- Giresun'da "Ülkede akış yoktu… Yolun geri kalanında onu aradın" (su yok)
  belirsiz; "Yol" önceki sahnede kurulmadığı için kopuk.
- Kırklareli: Venüs "kapıda" ama Satürn'ün kuledeki sahnesine eklemlenme
  cümlesi ("ikisini aynı bakışta göremezdin") okuru yorabiliyor.
- LLM kıyası bu çalışmada yapılmadı (GEMINI_API_KEY yok).

## 26 Ekim 2026

Denenen haritalar (tarih saat il):
- 1974-02-17 09:50 Kütahya
- 2006-10-05 23:20 Zonguldak
- 1986-06-29 05:35 Bitlis

Bulgu: Eksik element paragrafı "Yolun geri kalanında onu aradın" diyordu;
"Yol" sonraki sahnelerde kuruluyor, bu yüzden Zonguldak ve Bitlis'te kopuk
okunuyordu (25 Ekim açık gözlemi). Düzeltme: "Ülkeyi baştan sona dolaşıp onu
aradın." Test: `test_eksik_element_henuz_kurulmamis_yola_gonderme_yapmaz`.

Açık gözlemler:
- Kütahya'da "kapalı devre" Satürn, Jüpiter, Uranüs diye anılıyor; açı listesinde
  gerçek üçgen Güneş-Satürn-Uranüs (Jüpiter-Satürn sapması ~2.4°); tutarlılık
  kontrol edilmeli.
- Zonguldak ve Bitlis'te "Ay ile Plüton / Neptün ile Plüton" sahnesinde Ay'ın
  ve Neptün'ün derece cümlesi bire bir aynı kalıpta (tekrar eden şablon).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 27 Ekim 2026

Denenen haritalar (tarih saat il):
- 1981-03-11 16:10 Erzurum
- 1997-08-25 01:40 Mardin
- 2010-11-30 12:05 Edirne
- 1968-05-02 19:30 Sivas

Bulgu: Sivas 1968'de Mars Alçalan'da, Neptün Yükselen'de (zıt uçlar) olduğu
hâlde metin "Yalnız değildi. Kapıda Neptün de vardı" diyordu; Edirne'de de
Güneş kulede, Neptün kapıda iken aynı kalıp, hemen ardından "Güneş'in
ülkeyle hiçbir bağı yoktu" ile çelişiyordu. Düzeltme: farklı açısal noktada
"Başka bir noktada da biri bekliyordu." Test:
`test_farkli_acisal_noktadaki_ikinci_cisim_yalniz_degildi_demez`.

Açık gözlemler:
- Edirne: "Güneş'i daha önce görmüştün" ardından hemen "Güneş yine oradaydı"
  art arda iki gönderme.
- Edirne açılışında Neptün ve Chiron için "henüz doğmamıştı… ufkun 5 derece
  altında" kalıbı iki kez bire bir tekrar ediyor.
- Mardin: Merkür gerileme sahnesinde "peşinden gitmedin" sonra "yanına
  oturdun" çelişkili.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 28 Ekim 2026

Denenen haritalar (tarih saat il):
- 1989-07-14 03:20 Van
- 1972-12-09 14:40 Antalya
- 2003-02-21 22:05 Samsun
- 1994-09-01 07:15 Hatay

Bulgu: Hatay'da en dar açı (Mars–Jüpiter üçgeni) önce "kapalı devre"
sahnesinde, sonra "dümdüz yol" sahnesinde aynı iki cisimle yeniden
anlatılıyordu. Düzeltme: `bolum_bag`, çift önceki metindeki "kapalı bir devre
buldun" cümlesinde geçiyorsa sahneyi atlıyor. Test:
`test_kapali_devredeki_cift_yol_sahnesinde_ikinci_kez_anlatilmaz`.

Açık gözlemler:
- Van/Antalya: yönetici/ağırlık merkezi sahnesinde, kapıda zaten tanıtılan
  cisim (Uranüs, Mars) "Ortaklık bölgesinde toplanmıştı" listesinde yeniden
  sayılıyor; tanıtılmış kişi yabancı gibi tekrar anılıyor.
- Samsun: "Venüs'ü daha önce görmüştün" — Venüs yalnızca açılıştaki "en
  yakın gezegen" cümlesinde geçiyor, sahnede değil.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 29 Ekim 2026

Denenen haritalar (tarih saat il):
- 1985-04-03 08:30 Rize
- 1979-11-18 17:45 Konya
- 2001-08-09 00:50 Muğla
- 1992-01-26 13:10 Kars

Bulgu: Rize'de omurga son durak olarak Merkür–Venüs açısını seçmişti ve
bağlantı cümlesi "Aynı Merkür bir kez daha karşına çıktı" diyordu; ama
`bolum_bag` omurgayı izlemeyip haritanın en dar açısını (Neptün–Plüton)
anlatıyordu — bağlantı boşa gidiyordu. Düzeltme: `Baglam.durak_ilgili`;
`bolum_bag` önce omurganın seçtiği çiftin açısını kullanıyor. Test:
`test_yol_sahnesi_omurganin_sectigi_aciyi_anlatir`.

Açık gözlemler:
- Konya: "Merkür ile tekrar karşılaştın" ardından "Ülkenin bir yarısında kimse
  yoktu" (boş yarım küre) sahnesi Merkür'e değmiyor; aynı tür bağlantı kopukluğu
  başka bölümlerde (bolum_bos vb.) da olabilir.
- Muğla ve Kars haritaları üretildi ama bu çalışmada ayrıntılı okunmadı.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 30 Ekim 2026

Denenen haritalar (tarih saat il):
- 1990-03-22 11:00 Trabzon
- 1983-12-05 21:30 Gaziantep
- 2008-07-17 04:10 Balıkesir

Bulgu: Gaziantep'te omurga ağırlık merkezi sahnesini kapıdan önce koyuyordu;
metin "kapıda değildi" diyordu (kapı henüz anlatılmamış) ve sonra üçüncü
sahnede "İlk durağın bodrum oldu" geliyordu. Düzeltme: kapı sahnesi
ağırlık merkezinden sonra gelirse "Bir durağın da … oldu", meclis sahnesi
"kapıda değildi" ekini yalnızca kapı daha önce anlatıldıysa kullanıyor.
Test: `test_kapi_sahnesi_agirlik_merkezinden_sonraysa_ilk_durak_denmez`.

Açık gözlemler:
- Trabzon: kapıda Neptün ve Güneş farklı noktada, sonra Ay-Satürn-Neptün
  meclisi Neptün'ü üçüncü kez anıyor (tanıtılmış kişi yabancı gibi).
- Balıkesir: "Venüs … Ülkenin geri kalanıyla hiçbir bağı yoktu" ama Venüs
  Güneş'le (Aslan 5°, Güneş Yengeç 24°) gömülü/yakın değil, doğru; yalnız
  cisim sahnesi makul.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 31 Ekim 2026

Denenen haritalar (tarih saat il):
- 1976-05-19 15:25 Çanakkale
- 1999-01-08 02:15 Denizli
- 1987-10-30 10:40 Adana

Bulgu: Adana'da Merkür meclis sahnesinde (Güneş, Merkür, Plüton) anıldıktan
sonra gerileme sahnesi "Bir de Merkür vardı" diyordu; Çanakkale'de de aynı
cisim gömülü sahnesinde anıldıktan sonra aynı kalıp geliyordu. Düzeltme:
`bolum_geri` cisim önceki metinde geçiyorsa "Merkür ise sen ona yaklaştıkça
uzaklaşıyordu" diyor. Test: `test_gerileyen_cisim_daha_once_anildiysa_bir_de_denmez`.

Açık gözlemler:
- Denizli: meclis üyeleri Güneş (Oğlak 17°) ve Kova'daki üç cisim, yayılım
  ~24°; metin "göğün aynı dar diliminde" diyor, iddia fazla güçlü.
- Çanakkale: Güneş–Venüs–Jüpiter meclisi ~16° yayılıyor, aynı "dar dilim" iddiası.
- Denizli kısa (166 kelime) ama tutarlı; gece doğanlar için anlatı akıyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 1 Kasım 2026

Denenen haritalar (tarih saat il):
- 1994-06-14 06:20 Sivas
- 1981-02-27 22:05 Edirne
- 2005-09-03 14:40 Van

Bulgu: Van'da saat 14:40 için giriş "3 Eylül 2005 öğlesi" diyordu; 14:00'ten
sonrası öğle sayılmaz. Düzeltme: `gunun_vakti` 11–14 öğlesi, 14–16
"öğleden sonrası", 16–19 ikindisi. Test: `test_gunun_vakti` genişletildi.

Açık gözlemler:
- Sivas: "Başka bir noktada da biri bekliyordu. Kulede Satürn de vardı" —
  kule daha önce tanıtılmamış, "de" ekiyle hafif kopuk.
- Edirne: "Mars ile Venüs ... görülemiyordu" ardından meclis sahnesi "o gece
  üçü birden göğün aynı dar diliminde" diyor; tutarlı ama gece/Güneş altta.
- Van: 'Chiron' on cisim sayımı dışında olduğu hâlde gerileme cümlesinde geçiyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 2 Kasım 2026

Denenen haritalar (tarih saat il):
- 1992-08-11 07:45 Erzurum
- 1978-04-02 18:20 Mersin
- 2001-12-25 12:30 Samsun

Bulgu: Samsun'da T-kare cümlesi "karşı karşıya, ve Mars ikisiyle birden
çekişiyor" diyordu (virgülden sonra "ve"). Düzeltme: "karşı karşıya; Mars ise
ikisiyle birden çekişiyor". Test: `test_t_kare_cumlesinde_virgulden_sonra_ve_yok`.

Açık gözlemler:
- Samsun: Merkür kulede anıldıktan sonra Güneş-Merkür-Venüs meclisinde üçüncü kez geçiyor.
- Erzurum: "Yolun iki ucu da yerinden kımıldamadığı için" dümdüz yol cümlesi, uçlardan Neptün gerileyen olduğu hâlde sabitlik iddia ediyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 3 Kasım 2026

Denenen haritalar (tarih saat il):
- 1983-03-21 05:50 Trabzon
- 1970-11-08 23:30 Kayseri
- 2012-07-16 16:10 Muğla
- 1996-01-30 09:05 Diyarbakır

Bulgu: Kayseri'de ikinci durak "Bir durağın da bodrum oldu" diyordu; kalıp
bozuk Türkçe (sahiplik ekiyle kopuk). Düzeltme: "Duraklarından biri de bodrum
oldu." Test: `test_kapi_sahnesi_agirlik_merkezinden_sonra...` genişletildi.

Açık gözlemler:
- Kayseri: "Başka bir noktada da biri bekliyordu. Kulede Satürn de vardı" hâlâ kopuk.
- Diyarbakır: "Jüpiter yine oradaydı" hemen "Jüpiter'i daha önce görmüştün" ardından; tekrarlı.
- Diyarbakır: Güneş-Mars-Uranüs "dar dilim" iddiası ~8° yayılıma rağmen.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 4 Kasım 2026

Denenen haritalar (tarih saat il):
- 1990-03-12 08:30 Antalya
- 1985-12-05 19:45 Gaziantep
- 2008-05-27 03:10 Eskişehir
- 1973-09-18 13:00 Malatya

Bulgu: "Dümdüz yol" sahnesi uçlardan biri gerileyen cisim olsa da "Yolun iki
ucu da yerinden kımıldamadığı için" diyordu (2 Kasım Erzurum gözlemi; Neptün
R). Düzeltme: uç gerileyense "Yolun uçlarından biri geriye doğru kayıyordu,
yine de yürümek kolaydı". Testler: `test_yol_sahnesi_gerileyen_uc_icin_...`,
`test_yol_sahnesi_sabit_uclar_icin_...`.

Açık gözlemler:
- Malatya: Merkür kulede, sonra meclis sahnesinde yeniden; Plüton da kulede
  "Yalnız değildi" ile sonra meclisde tekrar anılıyor.
- Gaziantep: "Merkür yine oradaydı" meclis sahnesinden hemen sonra, boş yarı
  sahnesinde Merkür'ün alakası belirsiz.
- Antalya/Gaziantep/Malatya: "Işığın içinde kaybolmuştu" Plüton (9°) / Uranüs (4°) için
  astrolojik olarak zorlama.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 5 Kasım 2026

Denenen haritalar (tarih saat il):
- 1988-06-09 10:20 Konya
- 1999-02-14 22:15 Van
- 1965-10-30 06:40 Sivas
- 2005-08-03 15:50 Edirne

Bulgu: Konya'da "dümdüz yol" sahnesinin iki ucu da (Merkür, Venüs) gerileyen
olduğu hâlde "Yolun uçlarından biri geriye doğru kayıyordu" deniyordu.
Düzeltme: iki uç da gerileyense "Yolun iki ucu da geriye doğru kayıyordu".
Test: `test_yol_sahnesi_iki_uc_da_gerileyense_biri_denmez`.

Açık gözlemler:
- Van: "Başka bir noktada da biri bekliyordu. Kapıda Mars da vardı" hâlâ kopuk.
- Sivas: "Güneş ile tekrar karşılaştın" ardından "kapıda değildi" belirsiz.
- Edirne: "Plüton'u daha önce görmüştün" ama Plüton hiç anılmamıştı; Güneş meclisi "Güneş, Ay, Satürn" ama giriş Merkür/Satürn gömülü diyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 6 Kasım 2026

Denenen haritalar (tarih saat il):
- 1992-04-08 11:25 Samsun
- 1978-12-19 02:40 Erzurum
- 2001-09-05 17:35 Mersin
- 1958-07-23 20:10 Denizli

Bulgu: Erzurum'da Plüton ufuktan 8° yukarıda olduğu hâlde "birkaç dakika önce
yükselmişti" deniyordu (8° ≈ 32 dk). Düzeltme: 10 dakikadan uzunsa "yaklaşık N
dakika önce yükselmişti". Test: `test_ufuktaki_cisim_yukselme_suresi_dereceyle_uyumlu`.

Açık gözlemler:
- Mersin: "Başka bir noktada da biri bekliyordu. Kapıda Neptün de vardı" hâlâ kopuk.
- Denizli: Venüs–Neptün "dümdüz yol" + Mars–Neptün-Güneş çekişmesi aynı haritada; Neptün üç sahnede.
- Erzurum: "ufkun 8 derece üstündeydi" aslında ekliptik farkı, yükseklik değil (söylem yaklaşık).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 7 Kasım 2026

Denenen haritalar (tarih saat il):
- 1994-05-17 09:15 Adana
- 1981-10-02 21:40 Kocaeli
- 2010-02-11 13:25 Hatay

Bulgu: Kapı sahnesinde ikinci cisim başka bir açısal noktadaysa "Başka bir
noktada da biri bekliyordu. Kulede Uranüs de vardı" deniyordu; art arda iki
yer belirteci kopuktu (4-6 Kasım'da üç kez açık gözlem olarak not edilmişti).
Düzeltme: "Kulede ise Uranüs bekliyordu; ikisini aynı bakışta göremezdin."
Testler: Sivas ve Malatya testleri yeni kalıba göre güncellendi.

Açık gözlemler:
- Kocaeli: Jüpiter ve Satürn Güneş'te "görülemiyor" denirken meclis sahnesinde
  ikisi de "dört kişi" arasında sayılıyor (tutarlı ama okuyucuya kopuk gelebilir).
- Adana: "Yolun uçlarından biri geriye doğru kayıyordu" Güneş–Uranüs için doğru (Uranüs R).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 8 Kasım 2026

Denenen haritalar (tarih saat il):
- 1996-01-25 07:05 Trabzon
- 1969-07-20 20:17 Diyarbakır
- 2013-11-30 16:40 Bursa
- 1975-04-02 23:55 Kayseri

Bulgu: Bursa'da Güneş batmışken (16:40, Kasım) açılış "ikindisi" diyor, sonra
"o gece" geçiyordu; vakit yalnızca saate bakıyordu. Düzeltme: Güneş ufkun
altındaysa öğle/ikindi vakitleri "akşamı" olur. Test:
`test_gunes_batmissa_acilis_ikindi_demez`.

Açık gözlemler:
- Trabzon: Güneş + Mars kapıda iken "Aynı Güneş bir kez daha karşına çıktı" boş yarı sahnesinde belirsiz.
- Kayseri: "Bodrumda ise Merkür bekliyordu" kapıdaki Neptün'e bağlanışı biraz sert.
- Diyarbakır: Merkür yalnız "kaybolmuştu" açılışta; ışık/görünürlük dili tutarlı.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 9 Kasım 2026

Denenen haritalar (tarih saat il):
- 1987-03-14 06:30 Antalya
- 1999-08-17 03:02 Kocaeli
- 2005-12-25 12:00 Van
- 1972-06-09 15:45 Sivas

Bulgu: Antalya'da ateş 3, toprak 3, su 3 (üçlü beraberlik) iken ülke sahnesi
"ağırlığı ışık tarafındaydı" diyordu; `max()` ilk elementi seçtiği için yanlış.
Düzeltme: üç ve üzeri beraberlikte "ışık, taş ve akış arasında eşit paylaşılmıştı".
Test: `test_uclu_element_beraberliginde_tek_madde_baskin_denmez`.

Açık gözlemler:
- Van: ateş 3 = hava 3 ikili beraberlikte hâlâ ilk elementi (ışık) seçiyor.
- Antalya: Jüpiter hem "henüz doğmamıştı" hem "kimse göremezdi" (ikisi birden fazla).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 10 Kasım 2026

Denenen harita: 2005-12-25 12:00 Van (9 Kasım'daki açık gözlemin takibi).

Bulgu: ateş 3 = hava 3 (ikili beraberlik) iken ülke sahnesi "ağırlığı ışık
tarafındaydı" diyordu. Düzeltme: ikili beraberlikte "ışık ile söz arasında eşit
paylaşılmıştı; ikisi birbirine denkti". Test:
`test_ikili_element_beraberliginde_tek_madde_baskin_denmez`.

Açık gözlemler:
- Antalya: Jüpiter hem "henüz doğmamıştı" hem "kimse göremezdi" (hâlâ açık).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 11 Kasım 2026

Denenen haritalar (tarih saat il):
- 1983-11-08 05:50 Muğla
- 1991-07-30 18:20 Ordu
- 2002-01-19 14:05 Şanlıurfa
- 1967-04-11 00:30 Tekirdağ

Bulgu: Muğla'da meclis (Güneş, Merkür, Satürn, Plüton) en uzak ikisi ~20°
ayrıyken "göğün aynı dar diliminde" deniyordu (4-5 Kasım Diyarbakır'da da
gözlenmişti). Düzeltme: yayılım 12°'yi aşarsa "aynı kuşağında; en uzak ikisinin
arası yaklaşık N derece". Test: `test_genis_yayilimli_meclis_dar_dilim_denmez`.

Açık gözlemler:
- Ordu: "Yürüdün ve ülkenin ağırlık merkezine vardın; kapıda değildi." hâlâ sert.
- Tekirdağ: Güneş ufkun altındayken meclis "o gece üçü birden gökyüzünde" diyor (Güneş görünmez).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 12 Kasım 2026

Denenen haritalar (tarih saat il):
- 1995-10-03 21:10 Erzurum
- 1978-02-26 09:15 Edirne
- 2010-05-21 23:40 Mardin

Bulgu: Erzurum'da "Merkür yine oradaydı." bağlantısından sonra gelen meclis
sahnesinde (Ay, Uranüs, Neptün) Merkür yoktu; bağlantı cümlesi havada kalıyordu.
Düzeltme: zincir girişi, ortak cisim yeni sahnenin metninde de anılıyorsa eklenir.
Test: `test_zincir_girisi_yeni_sahnede_anilmayan_cismi_yine_demez`.

Açık gözlemler:
- Erzurum: Merkür gömülü sahnesinden hemen sonra "Merkür ise sen ona yaklaştıkça…" gerileme sahnesi tekrarlı hissettiriyor.
- Mardin: "Biri Balık 27., öteki Başak 27." dümdüz yol sahnesi iyi; kapalı devre sahnesi kısa.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 13 Kasım 2026

Denenen haritalar (tarih saat il):
- 1989-09-12 07:45 Samsun
- 2001-02-03 22:10 Gaziantep
- 1980-06-25 13:30 Eskişehir
- 1993-12-01 04:20 Konya

Bulgu: CLI çıktısında başlık `str.upper()` ile büyütüldüğü için "Ateşi olmayan
ülke" -> "ATEŞI OLMAYAN ÜLKE" (noktalı İ kayboluyordu). Düzeltme:
`turkce.buyuk_metin` (i->İ, ı->I) ve cli.py bunu kullanıyor. Test:
`test_buyuk_metin_turkce_i_harflerini_dogru_buyutur`.

Açık gözlemler:
- Samsun: Jüpiter "kulede" + Neptün "bodrumda" sonrası "ikisini aynı bakışta göremezdin" biraz mekanik.
- Konya: kapı sahnesi sonrası kapanış çok kısa (187 kelime); Merkür/Venüs/Plüton meclisinde Güneş görünmezken "o gece üçü birden" iddiası.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 14 Kasım 2026

Denenen haritalar (tarih saat il):
- 1984-01-22 10:10 Bolu
- 1997-11-09 19:35 Isparta
- 2003-06-30 02:50 Artvin
- 1969-03-03 16:15 Manisa

Bulgu: Bolu'da yalnız Chiron gerileyendi ama cümle "görünüyorlardı" (çoğul)
diye bitiyordu. Düzeltme: tek cisimde "görünüyordu". Test:
`test_tek_gerileyen_cisim_icin_cogul_fiil_kullanilmaz`.

Açık gözlemler:
- Isparta: Güneş batmışken (19:35) "bunların bir kısmı ufkun altındaydı" kapanışı belirsiz; "O gece üçü birden göğün aynı kuşağında" Güneş'siz meclis için hâlâ iddialı.
- Artvin: gece 02:50'de meclis (Güneş, Ay, Satürn) "o gece üçü birden gökyüzünde" — Güneş ufkun altında (11 Kasım'daki gözlem sürüyor).
- Manisa: Merkür "Taşıdığı haberi verecek kimse bulamaz" cümlesi geniş zaman, anlatının geçmişiyle uyumsuz.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 15 Kasım 2026

Denenen haritalar (tarih saat il):
- 1975-08-17 11:25 Kayseri
- 1988-12-24 23:05 Trabzon
- 2006-04-02 06:40 Van

Bulgu: Güneş ufkun altındayken (gece) Güneş'i içeren meclis sahnesi "o gece
dördü birden göğün aynı kuşağında" diyordu (Tekirdağ/Artvin/Isparta/Konya'da
da gözlenen açık sorun). Düzeltme: Güneş meclisteyse ve gece ise "Haritada
öyleydiler; Güneş ufkun altında olduğundan gökyüzünde seçilemezdi ama diziliş
yerindeydi". Test: `test_gunes_ufuk_altindayken_meclis_gokyuzunde_birden_denmez`.

Açık gözlemler:
- Trabzon: gece 23:05'te "Güneş'e yakın olduğu için görülemiyordu" (gömülü cisimler) — gece zaten hiçbiri görünmez, cümle gece için anlamsız.
- Trabzon: "Hava hiçbir yerde yoktu" cümlesi element adı olarak muğlak (hava = atmosfer okunabilir).
- Van: 216 kelime, kısa; kapanış "çıkarken onu içeri kendinin getirmiş olduğunu fark ettin" tekrarlı kalıp (Toprak/Hava/Ateş eksikliği hep aynı).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 16 Kasım 2026

Denenen haritalar (tarih saat il):
- 1991-07-14 15:50 Sivas
- 1983-03-28 05:30 Hatay
- 2000-11-11 12:00 Rize

Bulgu: Hatay'da gece meclisi cümlesi "Haritada öyleydiler; ... yerindeydi: göğün
aynı kuşağında duruyordu" öznesiz ve çoğul/tekil uyumsuzdu. Düzeltme:
"seçilemezlerdi ama diziliş yerindeydi: hepsi göğün aynı ... duruyordu".
Test: `test_gece_meclisi_cumlesi_ozneyi_kaybetmez`.

Açık gözlemler:
- Sivas: "Yolun iki ucu da yerinden kımıldamadığı için yürümek kolaydı" süslü ama anlam bulanık; Satürn "Saydığı şeyi kimseye bildirmez" geniş zaman.
- Rize: "Bodrumda ise Jüpiter bekliyordu; ikisini aynı bakışta göremezdin" mekanik kalıp (Samsun'da da vardı).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 17 Kasım 2026

Denenen haritalar (tarih saat il):
- 1979-05-19 08:20 Edirne
- 1993-09-03 21:45 Erzurum
- 2010-01-15 14:05 Muğla
- 1966-10-27 03:10 Gaziantep

Bulgu: Muğla'da Güneş tutulması sahnesi "Ay, Güneş'in önünden geçti ve gündüz
kısa bir süre karardı" diyordu; tespit yalnız yeniay-düğüm geometrisi (15,4°
eşiği), 15 Ocak 2010 halkalı tutulması Türkiye'den görülmedi. Düzeltme: "tutulma
mevsimiydi, Ay Güneş'in önünden geçebilecek kadar hizadaydı" (yerel iddia yok).
Test: `test_gunes_tutulmasi_gunduz_yerel_kararma_iddia_etmez`.

Açık gözlemler:
- Erzurum: "İlk durağın arka kapı oldu" ve "Bodrumda ... ikisini aynı bakışta göremezdin" mekanik kalıp (Samsun/Rize'de de var).
- Edirne: "taş ağırdır" element cümlesi Toprak 5 için iyi; kapanış kısa (185 kelime).
- Gaziantep: gece 03:10 meclis cümlesi artık uyumlu; "Güneş ile Jüpiter aynı anda haklı olamazdı" iyi.
- Mugla/Muğla: CLI'a ASCII girilirse ("Mugla") metinde ASCII kalıyor, yer adı kanonikleştirilmiyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 18 Kasım 2026

Denenen haritalar (tarih saat il):
- 1972-02-09 07:15 Çanakkale
- 1995-08-21 17:40 Adana
- 2008-12-05 22:30 Kars
- 1981-06-12 13:00 Mardin

Bulgu: Çanakkale'de 07:15 doğumu (Güneş ufkun 2° altında, şafak) sabah diye
açılıp "O gece, Çanakkale üstünde…" diye kapanıyordu. Düzeltme: Güneş ufkun
altında ve saat "sabahı" aralığındaysa gece kapanışı "o sabah" / "şafak
sökmemişti" der. Test: `test_safak_dogumunda_kapanis_o_gece_demez`.

Açık gözlemler:
- Adana: "gündüzdü ve hiçbiri görünmüyordu" — yalnız Güneş'e gömülü Venüs görünmezdi, Jüpiter/Ay görünebilirdi; iddia fazla geniş.
- Kars/Adana: "Yolun iki ucu da yerinden kımıldamadığı için yürümek kolaydı" kalıbı kavuşumlarda tekrar (Sivas'ta da vardı).
- Çanakkale: "Kulede Neptün... ikisini aynı bakışta göremezdin" mekanik kalıp sürüyor.
- Mardin: "Güneş ile Plüton hiç buluşmadılar" üçgen için okunabilir, "Yolun uçlarından biri geriye doğru kayıyordu" iyi.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 19 Kasım 2026

Denenen haritalar (tarih saat il):
- 1988-03-22 10:10 Trabzon
- 1975-11-30 23:50 Konya
- 2003-06-08 16:25 Antalya
- 1969-09-17 04:40 Van

Bulgu: Van'da "Plüton henüz doğmamıştı; ufkun 4 derece altında, ~14 dakika sonra
çıkacaktı" deniyordu; oysa Plüton'un ekliptik enlemi 15° ve gerçekte (swisseph
rise_trans) ~7 dk önce doğmuştu. Ufuk cümlesi yalnız boylam farkına dayanır,
enlemi büyük cisimde (Plüton, Ay, Merkür) yanlış. Düzeltme: |enlem| > 3° olan
cisim `ufuktakiler`den çıkarıldı (ENLEM_ESIGI). Test:
`test_ufuk_cumlesi_yuksek_enlemli_cismi_kurmaz`; Erzurum testi Plüton yerine
Merkür (06:20) örneğine taşındı (eski Plüton iddiası da yanlıştı).

Açık gözlemler:
- Antalya: başlık "KAPIDA DURANLAR" ama kapı sahnesi yok, 191 kelime kısa.
- Van: şafaktan ~10 dk önce kapanış "Van üstünde gece vardı" alacakaranlık için sert.
- Konya (gece yarısı): "Güneş'e o kadar yakındı ki hiçbiri görülemiyordu" gece için gereksiz gerekçe.
- Trabzon/Konya/Van: "Bodrum/Kule ... ikisini aynı bakışta göremezdin" ve "Hangisinin sana yol gösterdiğini..." mekanik kalıplar sürüyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 20 Kasım 2026

Denenen haritalar (tarih saat il):
- 1982-04-14 12:30 Sivas
- 1990-12-02 06:05 Malatya
- 2001-08-25 20:15 Samsun
- 1977-02-18 15:40 Denizli

Bulgu: Sivas'ta Merkür kule sahnesinde "Merkür de oradaydı" diye anılıyor,
hemen ardından "Ülkede bir kişi daha vardı ve onu hiç göremedin: Merkür"
deniyordu (tekrar + çelişki). Düzeltme: gömülü cisim önceki sahnede
"X de oradaydı" diye geçtiyse gömülü-cisim sahnesi atlanır. Test:
`test_gomulu_cisim_onceki_sahnede_anildiysa_bir_kisi_daha_denmez`.

Açık gözlemler:
- Samsun: yalnız 216 kelime, kısa; "Anlattığını doğrulayacak kimse yoktur" geniş zaman.
- Malatya: dolunay Ay'ı şafakta (ufuk altı Güneş) için kapanış "gökyüzündekilerin hepsi görünmüyordu" — Ay görünürdü, iddia geniş.
- Denizli/Sivas: gündüz kapanışı "hiçbiri görünmüyordu" (Ay/Venüs görünebilir; Adana'daki gözlem sürüyor).
- "Bodrum/Arka kapı ... ikisini aynı bakışta göremezdin" mekanik kalıp sürüyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 21 Kasım 2026

Denenen haritalar (tarih saat il):
- 1993-05-17 09:20 Eskişehir
- 1966-10-03 18:50 Edirne
- 2010-01-29 02:15 Rize
- 1985-07-07 14:05 Gaziantep

Bulgu: Rize'de geri sahnesi "Mars ise sen ona yaklaştıkça uzaklaşıyordu"
diye, element paragrafının hemen ardından başlıyordu; Mars yalnız açılışta
anılmıştı, "ise" karşıtlık bağlacı havada kalıyordu. Düzeltme: "ise" yalnız
hemen önceki paragraf cismi anıyorsa kullanılır, yoksa "Mars, sen ona
yaklaştıkça…". Test: `test_gerileyen_cisim_yalniz_acilista_anildiysa_ise_baglaci_kullanilmaz`.

Açık gözlemler:
- Eskişehir: gündüz doğumda Uranüs "batı ufkundan 3,3 derece ötede, tam orada bulurdun" deniyor, sonra "hiçbiri görünmüyordu" (görünmez dış gezegen için tutarlı ama gündüz/ufuk vurgusu zayıf).
- Gaziantep/Eskişehir: gündüz kapanışı "hiçbiri görünmüyordu" iddiası sürüyor.
- Rize: "ağırlık merkezine vardın; kapıda değildi" bodrum durağıyla biraz tuhaf.
- "Kule/Arka kapı ... ikisini aynı bakışta göremezdin" mekanik kalıp sürüyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 22 Kasım 2026

Denenen haritalar (tarih saat il):
- 1996-03-09 11:45 Bolu
- 1984-09-25 21:10 Kırıkkale
- 2006-01-15 05:30 Erzincan
- 1973-07-30 13:15 Giresun

Bulgu: Giresun'da yeni ay Güneş'in ışığında kayıpken kule sahnesi "onu tam
orada bulurdun" diyor, hikâyenin başı ise "gökyüzünde hiç görünmüyordu"
diyordu (çelişki). Düzeltme: açısal noktadaki cisim Güneş'e ≤10° yakınsa
kapanış "Gökyüzünde onu seçemezdin…; ama haritada tam oradaydı" olur. Test:
`test_kule_sahnesi_gorunmez_cisim_icin_tam_orada_bulurdun_demez`.

Açık gözlemler:
- Kırıkkale: kapanış "bunların bir kısmı ufkun altındaydı" — üçü de ufuk altında olabilir; "bir kısmı" zayıf.
- Kırıkkale: Ay Düğümü "doğu ufkunun 2 derece üstündeydi" cisim gibi anlatılıyor.
- Giresun: "ağırlık merkezine vardın; kapıda değildi" tuhaf; "hiçbiri görünmüyordu" gündüz iddiası sürüyor.
- Bolu/Erzincan: "Güneş'e o kadar yakındı ki hiçbiri görülemiyordu" Satürn gibi 17° uzak cisme de yazılabiliyor mu kontrol edilmeli.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 23 Kasım 2026

Denenen haritalar (tarih saat il):
- 1988-06-21 04:40 Trabzon
- 1971-11-11 23:50 Van
- 2003-03-30 16:25 Kayseri
- 1995-09-09 08:10 Mardin

Bulgu: Van'da Neptün Dip noktada (ufkun çok altı) iken bodrum sahnesi
"gökyüzüne bakabilseydin onu tam orada bulurdun" diyordu; fiziksel olarak
yanlış. Düzeltme: bodrumda kapanış "yerin altındaydı; ama haritada tam
oradaydı". Test: `test_bodrum_sahnesi_dip_noktadaki_cisim_icin_gokyuzunde_bulurdun_demez`.

Açık gözlemler:
- Trabzon: Güneş ufkun 3° altındayken kapıda "tam orada bulurdun" (Yükselen için aynı sorun, ufuk altı Güneş/cisim).
- Van: kapanış "gökyüzündekilerin hepsi görünmüyordu" belirsiz ("hiçbiri" demeli).
- Kayseri: yalnız 199 kelime, kısa; gündüz kapanışı "hiçbiri görünmüyordu" sürüyor.
- Mardin: Güneş'ten 5° uzak Venüs "kimse göremezdi" ile Merkür'ün şafak anlatımı tutarlı.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 24 Kasım 2026

Denenen haritalar (tarih saat il):
- 1979-12-02 07:35 Sivas
- 2001-08-14 20:40 Muğla
- 1990-02-18 12:10 Tekirdağ
- 1968-04-25 03:05 Hakkari

Bulgu: Sivas'ta Güneş ufkun altındayken (Yükselen'e 0,8° yakın, henüz doğmamış)
kapı sahnesi "gökyüzüne bakabilseydin onu tam orada bulurdun" diyordu; Hakkari'de
Ay için aynı yanlış. Düzeltme: kapıda boylamı Yükselen'den büyük (ufuk altı)
cisim için "Henüz doğmamıştı, ufkun altındaydı; …ama haritada tam oradaydı".
Test: `test_kapi_sahnesi_ufkun_altindaki_cisim_icin_gokyuzunde_bulurdun_demez`.

Açık gözlemler:
- Sivas/Hakkari: "Güneş ufkun altında olduğundan gökyüzünde seçilemezlerdi" ile Ay'ın sonraki sahnede "Ay'ı daha önce görmüştün" çelişkisi (Hakkari, Ay henüz doğmamışken).
- Hakkari: Merkür "1.33 AB" ondalık ayracı noktalı (virgül olmalı).
- Muğla: "ağırlık merkezi / kapıda değildi" tuhaflığı sürüyor; Tekirdağ gündüz Güneş kulede "bulurdun" kabul edilebilir.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 25 Kasım 2026

Denenen haritalar (tarih saat il):
- 1982-05-17 10:20 Edirne
- 1999-10-03 18:45 Sinop
- 1977-01-28 02:15 Antalya
- 2010-07-07 15:30 Erzurum

Bulgu: Gece kapanışı "gökyüzündekilerin hepsi görünmüyordu" hem "hiçbiri"
hem "hepsi değil" diye okunuyordu; öteki gece kapanışında da "bir kısmı …
ve hiç görünmüyordu" çelişkisi vardı. Düzeltme: "bazılarını gökte
bulabilirdin, bazılarını bulamazdın" ve "hiç" atıldı. Test:
`test_gece_kapanislari_hepsi_gorunmuyordu_belirsizligi_tasimaz`.

Açık gözlemler:
- Erzurum: Ay batı ufkuna 1,6° iken kulede/arka kapıda "bulurdun", kapanış ise gündüz "hiçbiri görünmüyordu" diyor (çelişki sürüyor).
- Edirne/Antalya: "ağırlık merkezine vardın; kapıda değildi" tuhaflığı sürüyor.
- Sinop: Güneş/Ay evresi ve Mars "yalnız" sahnesi tutarlı; Antalya'da "Ay ile Uranüs karşı karşıya" listede görünmeyen 4,9° orb'lu karşıtlığı anıyor (kabul edilebilir).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 26 Kasım 2026

Denenen haritalar (tarih saat il):
- 1992-12-12 09:05 Ordu
- 1985-04-03 22:30 Denizli
- 2008-08-19 14:50 Malatya
- 1975-10-21 00:40 Aydın

Bulgu: Ordu'da Ay batı ufkunun 3° altında (6. ev, batmış) iken arka kapı
sahnesi "gökyüzüne bakabilseydin onu tam orada bulurdun" diyordu. Düzeltme:
arka kapıda boylamı Alçalan'dan küçük (≤8°) cisim için "Çoktan batmıştı,
ufkun altındaydı; …ama haritada tam oradaydı". Test:
`test_arka_kapi_sahnesi_batmis_cisim_icin_gokyuzunde_bulurdun_demez`.

Açık gözlemler:
- Denizli: Güneş ufkun altındaki gece sahnesinde "Güneş ufkun altında olduğundan" doğru, ama "Venüs ile Merkür ... yarım dereceden az" gece 22:30'da Güneş'le anılması garip ("gökyüzünde hiçbiri seçilemiyordu" gece için gereksiz).
- Aydın: Uranüs Güneş'e 6° "o dönem boyunca hiç kimse onu göremezdi" gece yarısı için anlamsız; bodrum Güneş ve kapıda Satürn "ikisini aynı bakışta göremezdin" tutarsız (Güneş yerin altında).
- Malatya: "Dümdüz yol" Ay–Plüton için "yarım dereceden az" sapma kalıbı; Satürn-Plüton "ağırlık merkezi" tuhaflığı sürüyor.
- Ordu: "Güneş'i daha önce görmüştün" Güneş 11. evde, kapanışa kopuk bağlanıyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 27 Kasım 2026

Denenen haritalar (tarih saat il):
- 1994-03-14 11:20 Samsun
- 1969-07-20 20:17 Gaziantep
- 2005-11-05 06:50 Bursa
- 1983-09-01 17:35 Eskişehir

Bulgu: Gaziantep'te Güneş ufkun altındayken (akşam 20:17) Merkür için "ışığın
içinde kaybolmuştu" deniyordu; o an gökte ışık yok. Düzeltme: gece için
"o günlerde gündüz de gece de hiç kimse onu göremezdi, çünkü Güneş'le birlikte
doğup batıyordu". Test: `test_gece_gorunmeyen_cisim_isik_icinde_kaybolmus_demez`.

Açık gözlemler:
- Eskişehir: gündüz kapanışı "bunların hiçbiri görünmüyordu" meclisteki Güneş için çelişkili (sürüyor).
- Gaziantep: "Ülkede bir kişi daha vardı… ışık onu yutmuştu" (motor.py ~660) gece varyantı hâlâ yok; çok cisimli gece varyantı da yok.
- Bursa: kapıda Güneş "2 derece" (giriş) ve "1,5 derece" (kapı) iki farklı sayıyla anılıyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 28 Kasım 2026

Denenen haritalar (tarih saat il):
- 1988-06-21 13:10 Kars
- 1971-02-09 05:25 Trabzon
- 2001-12-30 23:50 Konya
- 1996-08-14 16:05 Van

Bulgu: Van'da gündüz kapanışı "bunların hiçbiri görünmüyordu. Gün ışığı
hepsini örtmüştü" diyordu; ama gerilim üçlüsünden Jüpiter ve Satürn ufkun
altındaydı (1. ve 3. ev), gün ışığı değil ufuk gizliyordu. Düzeltme:
"hiçbiri seçilemiyordu; kimi ufkun altındaydı, kimini gün ışığı örtmüştü".
Test: `test_gunduz_kapanislari_gun_isigi_hepsini_ortmustu_demez`.

Açık gözlemler:
- Trabzon: "Bodrumda ise Satürn bekliyordu; ikisini aynı bakışta göremezdin" - "ikisi" kimlerdir belirsiz (kapıdaki Merkür + Satürn).
- Kars/Trabzon/Konya: "ağırlık merkezine vardın; kapıda değildi" tuhaflığı sürüyor.
- Konya: Güneş altta, Venüs "birkaç adım ötede" ama 3. evde; kabul edilebilir.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 29 Kasım 2026

Denenen haritalar (tarih saat il):
- 1984-05-09 08:15 Kayseri
- 1973-11-23 21:05 Mersin
- 2012-03-17 04:40 Afyonkarahisar
- 1995-09-29 13:55 Diyarbakır
- 1966-01-06 18:30 Çorum

Bulgu: Çorum'da Mars batı ufkunun tam üzerindeyken (0,0°) arka kapı sahnesi
"batı ufkundan yalnızca 0,0 derece ötede" diyordu. Düzeltme: sıfır uzaklıkta
"tam batı ufkunun çizgisinde". Test:
`test_arka_kapi_ufuk_cizgisindeki_cisim_icin_sifir_derece_ötede_demez`.

Açık gözlemler:
- Diyarbakır 13:55: öğleden sonra Uranüs/Neptün için "birkaç dakika önce yükselmişti" gündüz görünürlüğü iması taşıyor; kulede "ikisini aynı bakışta göremezdin" yine belirsiz.
- Mersin: Neptün/Güneş gece cümlesi doğru; "o gece, ... gündüz de gece de" iç çelişki yok ama ağır.
- Afyonkarahisar: "Güneş ufkun altında olduğundan ... seçilemezlerdi" doğru; kimlik bölgesi "34 derece" kuşak ifadesi kabul edilebilir.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 30 Kasım 2026

Denenen haritalar (tarih saat il):
- 1979-04-02 15:40 Adana
- 1991-12-12 03:10 Sivas
- 2008-07-27 22:30 Muğla
- 1957-10-04 10:00 Erzurum

Bulgu: Muğla'da gece (22:30, Güneş ufkun altında) gömülü Merkür için
"ışık onu yutmuştu" deniyordu. Düzeltme: gece varyantı ("gökte onu ayırt
edecek bir yer kalmamıştı"). Test: `test_gece_gomulu_cisim_isik_onu_yutmustu_demez`.

Açık gözlemler:
- Muğla: kule+kapı "ikisini aynı bakışta göremezdin" belirsizliği sürüyor; Uranüs "birkaç dakika önce yükselmişti" gece, sorun yok.
- Sivas: "Ülkenin yarısında kimse yoktu... 201 derece" kabul edilebilir; "kapıda değildi" tuhaflığı sürüyor.
- Adana/Erzurum: belirgin hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 1 Aralık 2026

Denenen haritalar (tarih saat il):
- 1987-02-14 12:00 Kırıkkale
- 1978-08-30 19:40 Rize
- 2003-06-11 01:20 Balıkesir
- 1990-11-02 07:30 Tokat

Bulgu: Rize'de 19:40'ta açılış "akşamı" derken kapanış "O gece, Rize
üstünde" diyordu. Düzeltme: akşam vaktinde (19-23, Güneş batmış) kapanış ve
`Baglam.an` "o akşam" / "akşam olmuştu" diyor. Test:
`test_aksam_dogumunda_kapanis_gece_demez`.

Açık gözlemler:
- Yalnız sahnesindeki "bulamaz/yoktur" geniş zaman kalıpları (sozluk.py `yalnizken`) geçmiş zamanlı anlatıda gnomik; tutarlı olduğu için bırakıldı.
- Kırıkkale/Tokat: "ağırlık merkezine vardın" tuhaflığı sürüyor; belirgin başka hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 2 Aralık 2026

Denenen haritalar (tarih saat il):
- 1982-03-21 06:10 Antalya
- 1969-07-20 16:45 Van
- 2001-10-09 23:50 Edirne
- 1994-12-25 11:25 Samsun

Bulgu: Kapı sahnesinde iki cisim farklı açısal noktalardayken "ikisini aynı
bakışta göremezdin" ifadesi (günlerdir açık gözlem) kimden söz ettiğini
belirsiz bırakıyordu. Düzeltme: iki cisim adıyla anılıyor ("Güneş ile Ay tek
bir bakışa sığmazdı"). Test:
`test_kapi_sahnesi_iki_cismi_adiyla_anar_belirsiz_ikisi_demez`.

Açık gözlemler:
- Samsun: Kule için "gökyüzünün en tepesinden" ifadesi Tepe (MC) noktası için yaklaşık; kabul edildi.
- Van 16:45: kapanış "hiçbiri seçilemiyordu" gündüz Ay için kesin değil; ince bir nokta.
- Edirne/Antalya: "ağırlık merkezine vardın; kapıda değildi" tuhaflığı sürüyor.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 3 Aralık 2026

Denenen haritalar (tarih saat il):
- 1975-05-17 04:30 Kütahya
- 1996-09-03 14:05 Trabzon
- 1984-01-08 21:15 Konya
- 2010-06-22 17:50 Hatay

Bulgu: Trabzon'da bodrum sahnesi "dipten yalnızca 3,9 derece ötede" dedikten
sonra "haritada tam oradaydı" diyordu (çelişki). Düzeltme: "o noktanın hemen
yanında duruyordu". Test: `test_bodrum_sahnesi_dipten_uzak_cisim_icin_tam_oradaydi_demez`.

Açık gözlemler:
- Kütahya: "Bozacak bir düzen bulamaz" (yalnızken, geniş zaman) hâlâ gnomik; bilinçli bırakıldı.
- Hatay/Trabzon: gündüz kapanışı "hiçbiri seçilemiyordu" doğru (cisimler ufkun altında/ışıkta); sorun yok.
- Konya: belirgin hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 4 Aralık 2026

Denenen haritalar (tarih saat il):
- 1983-09-15 08:20 Malatya
- 2005-02-27 13:35 Aydın
- 1972-12-05 20:45 Kars
- 1999-05-30 05:05 Mersin

Bulgu: Kapı/arka kapı sahnesinde ("Güneş doğu ufkundan yalnızca 6,9 derece
ötede… haritada tam oradaydı", Aydın'da Mars 1,6°) uzaklık söylendikten sonra
"tam oradaydı" çelişiyordu (dünkü bodrum düzeltmesinin aynısı). Düzeltme:
"o noktanın hemen yanında duruyordu". Test:
`test_kapi_ve_arka_kapi_sahnesi_ufuktan_uzak_cisim_icin_tam_oradaydi_demez`.

Açık gözlemler:
- Işığa karışan cisim dalında ("ışığa karışmıştı; ama haritada tam oradaydı") da aynı çelişki olabilir; uzaklık cümlesi yoksa sorun yok, izlenecek.
- Kars: Güneş ufkun altında, meclis "kök bölgesi" doğru; "Neptün gündüz de gece de görünmezdi" Güneş'e 8° için kabul edilebilir.
- Malatya/Kars: belirgin başka hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 5 Aralık 2026

Denenen haritalar (tarih saat il):
- 1991-04-12 07:40 Sivas
- 1978-11-02 18:25 Muğla
- 2003-08-19 02:10 Diyarbakır
- 1965-06-06 12:00 Eskişehir

Bulgu: Muğla'da arka kapıda "batı ufkundan yalnızca 1,2 derece ötede… ışığa
karışmıştı; ama haritada tam oradaydı" (dünkü notta izlenecek denen dal)
çelişiyordu. Düzeltme: "o noktanın hemen yanında duruyordu". Test:
`test_isiga_karisan_cisim_icin_uzaklik_sonrasi_tam_oradaydi_demez`.

Açık gözlemler:
- Eskişehir: gündüz ışığa karışan Merkür/Jüpiter'li ortaklık için "Gökyüzünde de öyleydiler" kabul edilebilir.
- Diyarbakır/Sivas: belirgin başka hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 6 Aralık 2026

Denenen haritalar (tarih saat il):
- 1988-03-21 10:10 Erzurum
- 2001-07-14 23:30 Antalya
- 1969-10-09 16:20 Tekirdağ
- 1994-12-25 06:45 Adana

Bulgu: Erzurum'da arka kapıda Satürn "batı ufkundan yalnızca 1,5 derece ötede"
iken "Çoktan batmıştı" deniyordu (yakınlıkla çelişki). Düzeltme: "Batmıştı,
ufkun altındaydı". Test: `test_arka_kapi_ufka_yakin_batmis_cisim_icin_coktan_demez`.

Açık gözlemler:
- Tekirdağ: Güneş'e gömülü Jüpiter girişte ve ayrı paragrafta iki kez anlatılıyor; tekrar hafif, izlenecek.
- Antalya/Adana: belirgin başka hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 7 Aralık 2026

Denenen haritalar (tarih saat il):
- 1980-05-17 09:15 Rize
- 1997-10-03 21:40 Van
- 2010-01-28 03:50 Edirne
- 1958-07-22 15:05 Samsun

Bulgu: Edirne'de kule sahnesinde Satürn "tepeden yalnızca 3,1 derece ötede"
iken "onu tam orada bulurdun" deniyordu (aynı çelişkinin görünür-cisim
dalı). Düzeltme: uzaklık ≥1° ise "o noktanın hemen yanında bulurdun". Test:
`test_kule_sahnesinde_tepeden_uzak_cisim_icin_tam_orada_bulurdun_demez`.

Açık gözlemler:
- Van: Mars/Plüton hem dümdüz yolda hem gündelik düzen bölgesinde geçiyor; tekrar hafif, izlenecek.
- Rize/Samsun: belirgin başka hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 8 Aralık 2026

Denenen haritalar (tarih saat il):
- 1975-02-14 11:30 Kayseri
- 1992-09-09 05:20 Trabzon
- 2005-12-01 19:05 Konya
- 1983-06-30 01:15 Gaziantep

Bulgu: Trabzon'da kapıda Güneş "doğu ufkundan yalnızca 7,9 derece ötede"
iken "o noktanın hemen yanında duruyordu" deniyordu (abartı). Düzeltme:
ufuktan ≥3° uzaksa kapı/arka kapıda "ufka yakın bir noktada duruyordu".
Test: `test_kapi_sahnesinde_ufuktan_7_derece_uzak_cisim_icin_hemen_yaninda_demez`.

Açık gözlemler:
- Kayseri/Konya/Gaziantep: belirgin başka hata yok (Konya T-kare gerçek, doğrulandı).
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 9 Aralık 2026

Denenen haritalar (tarih saat il):
- 1971-04-03 12:40 Sivas
- 2003-08-19 20:10 Malatya
- 1986-11-05 04:30 Bursa
- 1999-02-27 17:45 Mardin

Bulgu: Mardin'de açılış "27 Şubat 1999 akşamı" derken Güneş batmış olduğu
için sahne "o gece üçü birden" diyordu (saat 17 = "ikindisi" aralığı, düzeltme
yalnızca açılışta yapılmıştı). Düzeltme: akşama çevirme `_vakit()` içine
alındı; açılış, `an` ve kapanış aynı vakti söylüyor. Test:
`test_kis_ikindisi_gunes_batmissa_her_yerde_ayni_vakit_denir`.

Açık gözlemler:
- Bursa 04:30: Güneş'e kavuşan cisimler için "yalnızca bir derece kadar" (gerçek orb 0,52°) hafif kaba; izlenecek.
- Sivas/Malatya: belirgin başka hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 10 Aralık 2026

Denenen haritalar (tarih saat il):
- 1968-03-21 06:05 Erzurum
- 1994-12-24 23:10 Antalya
- 2001-07-07 15:20 Çanakkale
- 1979-10-29 10:55 Diyarbakır
- 2012-05-05 00:40 Sinop

Bulgu: Erzurum'da Satürn Güneş/Merkür/Venüs ile aynı mecliste anılıyor, sonra
"yalnız" sahnesi "ülkenin geri kalanıyla hiçbir bağı yoktu" diyordu
(çelişki). Düzeltme: önceden anılmış cisim için "kimseyle açı kurmuyordu".
Test: `test_yalniz_cisim_mecliste_anildiysa_geri_kalanla_bagi_yoktu_denmez`.

Açık gözlemler:
- Antalya/Çanakkale/Diyarbakır/Sinop: belirgin başka hata yok (Diyarbakır 184° boşluk hesabı doğrulandı).
- Antalya 23:10: Merkür için "gündüz de gece de kimse göremezdi" hafif abartılı; izlenecek.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 11 Aralık 2026

Denenen haritalar (tarih saat il):
- 1989-01-17 08:25 Edirne
- 1996-08-08 22:45 Van
- 1977-05-23 13:35 Muğla
- 2008-10-12 03:50 Ordu

Bulgu: Açılıştaki "en yakın gezegen" cümlesi "0.77 astronomi birimi" diye
nokta ondalıklı yazılıyordu; metnin geri kalanı Türkçe virgül kullanıyor
("1,1 derece"). Düzeltme: `gokyuzu.py` ondalık ayracı virgüle çevriliyor.
Test: `test_en_yakin_gezegen_uzakligi_turkce_ondalik_virgulle_yazilir`.

Açık gözlemler:
- Edirne/Van/Muğla/Ordu: ev/açısal nokta iddiaları (IC, DSC, MC mesafeleri) elle doğrulandı, tutarlı.
- Van kulesinde "birkaç adım ötede" denen Uranüs MC'den 6,8° uzak; sınırda, izlenecek.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 12 Aralık 2026

Denenen haritalar (tarih saat il):
- 1982-06-14 09:15 Trabzon
- 1991-09-30 18:50 Kars
- 2005-02-11 02:25 Şanlıurfa
- 1975-12-01 14:05 Eskişehir

Bulgu: Kars'ta gece meclisi (Güneş, Mars, Plüton) "Güneş ufkun altında
olduğundan gökyüzünde seçilemezlerdi" diyordu; oysa Mars ve Plüton Güneş'ten
~40° uzak, Güneş battı diye görünmez olmaz. Düzeltme: üyelerin hepsi Güneş'e
≤10° yakınsa eski cümle; değilse "onu (Güneş'i) gökte bulamazdın" deniyor.
Test: `test_gece_meclisinde_gunesten_uzak_uyeler_seçilemezlerdi_denmez`
(Hatay testi buna uyacak şekilde gevşetildi).

Açık gözlemler:
- Trabzon/Şanlıurfa/Eskişehir: belirgin başka hata yok. "Kapıyı çalmadan girdin ve konuşma kesilmedi" her meclis sahnesinde aynen geçiyor; kalıp tekrarı, ileride çeşitlendirilebilir.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 13 Aralık 2026

Denenen haritalar (tarih saat il):
- 1985-03-08 07:10 Rize
- 1972-10-14 21:35 Aydın
- 2018-01-29 12:05 Nevşehir
- 1996-06-21 05:15 Hakkâri

Bulgu: En dar açı sahnesi her açı türünde "Ülkeden geçen dümdüz bir yol vardı…
yürümek kolaydı" diyordu; kare (90°) için ("aynı anda haklı olamazdı") bu
çelişkili (Rize: Ay–Neptün, Aydın: Jüpiter–Plüton). Düzeltme: kare açısında
"iki yol dik açıyla kesişiyordu, kavşakta durdun… zor olan hangi yöne
yürüyeceğini seçmekti". Test: `test_kare_acisi_icin_dumduz_yol_denmez`.

Açık gözlemler:
- Kavuşum için de "yolun iki ucu" imgesi zayıf (ikisi aynı noktada); izlenecek.
- Nevşehir (çocuk tonu): "Geldiği yerde kimseyi bulamaz" kip uyumsuz (geniş zaman, anlatı geçmiş); izlenecek.
- Hakkâri/Nevşehir/Aydın: başka belirgin hata yok.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 14 Aralık 2026

Denenen haritalar (tarih saat il):
- 1968-04-03 16:40 Konya
- 2001-11-22 00:30 Gaziantep
- 1993-07-19 11:20 Samsun
- 1980-02-27 19:55 Erzurum

Bulgu: Gaziantep'te yolun kenarındaki yalnız Neptün için "kimse onun orada
olduğundan emin olamaz" geniş zamanda kalıyordu; anlatı geçmiş zamanda (13
Aralık'ta da gözlenmişti). Düzeltme: `sozluk.py` Neptün `yalnizken` →
"emin olamazdı". Test: `test_yalniz_neptun_gecmis_zamanla_anlatilir`.

Açık gözlemler:
- Erzurum: aynı Mars–Jüpiter çifti hem "dümdüz yol"da hem meclis sahnesinde anılıyor (kavuşum + meclis çakışması); izlenecek.
- Diğer yalnızken cümleleri ("anlatmaz", "bulamaz") karakter huyu olarak geniş zamanda; tutarsız ama kabul edilebilir.
- Konya/Samsun: ufuk ve açı iddiaları elle doğrulandı, tutarlı.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 15 Aralık 2026

Denenen haritalar (tarih saat il):
- 1990-05-04 10:30 Bursa
- 1971-11-09 23:50 Mersin
- 2012-03-21 15:15 Kayseri
- 1999-08-17 03:02 Kocaeli

Bulgu: "Kapalı devre" sahnesi (büyük üçgen) en sıkı üçlüyü değil, ilk
bulunanı anlatıyordu. Bursa'da Ay–Merkür–Neptün (toplam orb ≈3,7°) varken
gevşek Ay–Merkür–Uranüs (≈7,3°) seçiliyordu. Düzeltme: `desenler.buyuk_ucgen`
toplam orbu en küçük üçlüyü seçiyor. Test:
`test_buyuk_ucgen_en_siki_ucluyu_secer`.

Açık gözlemler:
- Mersin/Kocaeli: kare ve T-kare sahneleri tutarlı; "Kapıyı çalmadan girdin" kalıbı yine tekrarlıyor.
- Bursa: "Ülkede bir kişi daha vardı" + sonra "Merkür ise…" aynı cismi iki sahnede anıyor; izlenecek.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 16 Aralık 2026

Denenen haritalar (tarih saat il):
- 1982-09-12 06:45 Sivas
- 1975-01-30 13:20 Van
- 2005-06-05 22:10 Antalya
- 1988-12-24 17:05 Edirne

Bulgu: Kapı/arka kapı sahnesinde cisim ufuktan 6,2° (Sivas, Güneş) ve 4,0°
(Van, Mars) uzaktayken kapanış "o noktanın hemen yanında bulurdun" diyordu
(`_kule_kapanis` genel dalı yalnız ≥1° ayrımı yapıyordu). Düzeltme: ≥3° için
"o noktanın çevresinde bulurdun". Testler:
`test_kapi_sahnesinde_ufuktan_6_derece_uzak_cisim_icin_hemen_yaninda_bulurdun_demez`,
Edirne testi güncellendi.

Açık gözlemler:
- Antalya/Edirne: "Merkür/Satürn ... hiçbiri seçilemiyordu" ve "yalnız değildi, birkaç adım ötede" tutarlı; belirgin hata yok.
- Edirne: "Aynı Satürn bir kez daha karşına çıktı" + "Satürn de oradaydı" Satürn üç sahnede anılıyor; izlenecek.
- Sivas: "bodrumda Neptün bekliyordu" cümlesi dipten uzaklık vermiyor; izlenecek.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 17 Aralık 2026

Denenen haritalar (tarih saat il):
- 1979-05-23 09:40 Trabzon
- 1994-02-11 18:25 Diyarbakır
- 2008-08-08 02:50 Eskişehir
- 1966-12-01 14:00 Malatya

Bulgu: Bodrum sahnesi kapanışı dipten 3,5° (Malatya, Ay) ve 3,9° uzaktaki
cisim için bile "haritada o noktanın hemen yanında duruyordu" diyordu; kapı/kule
sahnelerinde ≥3° için yapılan düzeltme bodruma uygulanmamıştı. Düzeltme:
`_kule_kapanis` bodrum dalında ≥3° için "o noktanın çevresinde duruyordu".
Testler: `test_bodrum_sahnesinde_dipten_3_derece_uzak_cisim_icin_hemen_yaninda_demez`,
3,9° testi güncellendi.

Açık gözlemler:
- Diyarbakır: Merkür gerileme sahnesinde zaman kipi karışık ("geri getirir"); karakter huyu olarak kabul edildi.
- Eskişehir: Mars–Uranüs karşıtı (orb 0,8°) hiç anlatılmadı, yalnız meclis sahnesi var; hikâye kısa kalıyor, izlenecek.
- Trabzon/Diyarbakır: ufuk ve görünürlük iddiaları tutarlı.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 18 Aralık 2026

Denenen haritalar (tarih saat il):
- 1985-03-14 07:15 Konya
- 1993-10-27 20:40 Samsun
- 1978-07-02 12:00 Erzurum
- 2001-01-19 04:30 Gaziantep

Bulgu: Mecliste anılmış, açısız cisim sahnesinde "kimseyle açı kurmuyordu"
geçmiş zamanla başlayıp "Taşıdığı haberi verecek kimse bulamaz." diye geniş
zamanla bitiyordu (`sozluk.KARAKTERLER[*].yalnizken` yalnız Neptün için geçmişti).
Düzeltme: dokuz karakterin hepsi geçmiş zamana alındı. Test:
`test_yalniz_cisim_cumlesi_gecmis_zamanda`.

Açık gözlemler:
- Konya/Samsun: "Kapıyı çalmadan girdin" kalıbı yine her mecliste; kalıp çeşitliliği izlenecek.
- Erzurum: Merkür gerileme/yalnız cümlesi dışında tutarlı; Güneş–Mars altmışlık sahnesi iyi.
- Gaziantep: "TEK BİR BÖLGEDE TOPLANANLAR" başlığı ve meclis tutarlı.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 19 Aralık 2026

Denenen haritalar (tarih saat il):
- 1990-04-08 15:30 Ordu
- 1972-11-03 23:15 Kars
- 1997-07-21 05:05 Mardin
- 1969-02-25 10:10 Bolu

Bulgu: Bolu'da gündüz (Güneş ufkun üstünde) batı ufkundaki Mars için arka kapı
kapanışı "onu tam orada bulurdun" diyordu; aynı hikâyenin sonu "gündüzdü ve
hiçbiri seçilemiyordu" diyerek çelişiyordu. Düzeltme: `_kule_kapanis` genel
dalında gündüz ve cisim Güneş/Ay/Venüs değilse "Gün ışığında onu seçemezdin;
ama haritada o noktada duruyordu". Test:
`test_gunduz_arka_kapida_gezegen_icin_gokte_bulurdun_demez`.

Açık gözlemler:
- Ordu: Venüs–Jüpiter üçgeni (orb 1,42°) anlatılmadı, hikâye 188 kelime; kısa kalıyor, izlenecek.
- Kars: "Güneş'i daha önce görmüştün" — Güneş ufkun altındayken "görmüştün" biraz çelişkili; izlenecek.
- Mardin: kapı/arka kapı çifti (Güneş–Neptün karşıtı) "dümdüz yol" sahnesinde yeniden anlatılıyor; izlenecek.
- "Kapıyı çalmadan girdin" kalıbı hâlâ her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 20 Aralık 2026

Denenen haritalar (tarih saat il):
- 1983-09-17 11:20 Rize
- 1976-03-06 21:50 Sivas
- 2010-12-31 00:10 Hatay
- 1999-06-14 16:35 Çanakkale

Bulgu: Çanakkale'de gündüz kulede Venüs için kapanış "gökyüzüne bakabilseydin
bulurdun" derken hikâyenin sonu "gündüzdü ve hiçbiri seçilemiyordu" diyordu
(gündüz kuralı Venüs'ü hariç tutuyordu). Düzeltme: gündüz kuralı yalnız
Güneş ve Ay'ı hariç tutar. Test:
`test_gunduz_kulede_venus_icin_gokte_bulurdun_demez`.

Açık gözlemler:
- Gündüz Güneş/Ay açısal noktadayken de kapanış "hiçbiri seçilemiyordu" diyebilir; izlenecek.
- Sivas/Hatay: "Kapıyı çalmadan girdin" kalıbı yine var.
- Hatay/Sivas: kapı sahnesi tutarlı.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 21 Aralık 2026

Denenen haritalar (tarih saat il):
- 1988-05-23 13:45 Adana
- 1974-12-12 02:20 Trabzon
- 1995-08-30 18:55 Edirne
- 2005-02-09 09:30 Van

Bulgu: Edirne'de Jüpiter Tepe'ye 1,1° yakındı, Plüton da aynı noktaya yakın
sayılıyordu ama Jüpiter'le arası 8,7°'ydi; sahne "oradaydı, birkaç adım
ötede" diyordu. Düzeltme: aynı açısal noktada olsa da iki cisim 5°'den uzaksa
"aynı kapının yakınındaydı, ama X ile arasında epey yol vardı" denir. Test:
`test_ayni_noktada_ama_uzak_ikinci_cisim_icin_birkac_adim_otede_demez`.

Açık gözlemler:
- Trabzon 02:20 (gece): birden çok cisim için "Güneş'e o kadar yakındı ki hiçbiri görülemiyordu" — gece Güneş zaten ufkun altında, asıl neden o; tek cisim dalındaki gece cümlesi çoklu dalda yok, izlenecek.
- Adana/Edirne/Van: "Kapıyı çalmadan girdin" kalıbı yine var.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 22 Aralık 2026

Denenen haritalar (tarih saat il):
- 1980-06-11 06:40 Malatya
- 1992-01-29 17:25 Muğla
- 2003-09-05 22:10 Kayseri
- 1966-04-17 13:05 Sinop

Bulgu: Muğla'da Güneş ufkun altındayken (akşam) birden çok cisim için
"Güneş'e o kadar yakındı ki hiçbiri görülemiyordu" deniyordu; asıl neden
Güneş'le birlikte doğup batmaları (21 Aralık'ta açık gözlem olarak not edilmişti).
Düzeltme: `gokyuzu.gorunmeyenler` çoklu dalı, Güneş ufkun altındaysa tek cisim
dalıyla aynı mantıkla "o günlerde gündüz de gece de hiçbiri görülemezdi, çünkü
Güneş'le birlikte doğup batıyorlardı" der. Test:
`test_gece_birden_cok_gorunmez_cisim_icin_o_kadar_yakindi_ki_demez`.

Açık gözlemler:
- Muğla: Ay–Jüpiter karesi (orb 0,01°) hiç anlatılmadı; en sıkı açı atlanıyor olabilir, izlenecek.
- Sinop: Güneş'e yakın Mars için "Ağırlığını hissettin, gelirdi" cümlesi belirsiz; izlenecek.
- Kayseri: "...yolun yarısından geri getirir" geniş zaman, anlatı geçmiş zamanda; izlenecek.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 23 Aralık 2026

Denenen haritalar (tarih saat il):
- 1971-11-03 04:50 Erzurum
- 1989-07-21 15:15 Antalya
- 2001-02-14 20:40 Gaziantep
- 1958-10-08 09:05 Bursa

Bulgu: Gaziantep'te geri giden Merkür sahnesi anlatı geçmiş zamandayken
"...yolun yarısından geri getirir" (geniş zaman) diyordu (22 Aralık'ta Kayseri'de
açık gözlem). Ayrıca Uranüs'ün `gerilerken` ifadesi şablonun kendi
"yüzü ileriye dönüktü ama adımları geriye gidiyordu" cümlesini aynen tekrar
ediyordu. Düzeltme: tüm `gerilerken` ifadeleri geçmiş zamana çevrildi, Uranüs'ünki
yeniden yazıldı (sozluk.py). Test:
`test_gerileyen_cisim_cumlesi_gecmis_zamanda_ve_tekrarsiz`.

Açık gözlemler:
- Erzurum: Venüs–Neptün–Jüpiter ~12° yayılımı "aynı dar dilim" diyor; sınırda, izlenecek.
- Antalya/Bursa gündüz kapanışı: Venüs/Ay gibi Güneş'ten uzak cisimler de "seçilemiyordu" kapsamında; izlenecek.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 24 Aralık 2026

Denenen haritalar (tarih saat il):
- 1983-03-27 11:15 Hatay
- 1999-10-19 23:50 Samsun
- 1962-08-02 05:30 Konya
- 2010-12-31 16:45 Çanakkale

Bulgu: Konya'da Güneş ufkun altında ama saat sabah (şafak) iken meclis sahnesi
"o gece üçü birden" diyordu, kapanış ise "o sabah" (tutarsız). Düzeltme:
`Baglam.an` sabah vaktinde "o sabah" döndürür. Test:
`test_safak_dogumunda_meclis_sahnesi_o_gece_demez`.

Açık gözlemler:
- "Ağırlığını hissettin, taşırdı/gelirdi; ama yüzünü hiç görmedin": geniş zaman fiil bu bağlamda belirsiz (Hatay).
- Çanakkale: ufkun altındaki Plüton, Güneş'in "yanında" anılıyor (haritada doğru, gökte görünmez); izlenecek.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 25 Aralık 2026

Denenen haritalar (tarih saat il):
- 1975-05-14 07:20 Trabzon
- 1994-09-30 18:10 Van
- 2005-12-02 02:15 Edirne
- 1987-02-08 12:00 Mardin

Bulgu: Kapı sahnesinde iki cisim birbirinden uzakken ("tek bir bakışa
sığmazdı") ardından her zaman "hangisinin sana yol gösterdiğini...
ayıramadın" geliyordu; uzak cisimler için çelişkili. Düzeltme: bu kapanış
yalnız yakın (≤5°) ikili için; uzaklar için "İkisi de seni çağırdı; birine
yürüdün, ötekini omzunun üzerinden gördün." Test:
`test_uzak_iki_kapi_cismi_icin_ayiramadin_denmez`.

Denendi, değişiklik gerekmedi: T-kare en sıkıyı seçiyor (aspect listesi zaten
orb'a göre sıralı; gözlemlenebilir fark yok).

Açık gözlemler:
- Van: Uranüs (çıplak gözle zor görünür) için "gökyüzüne bakabilseydin, onu tam orada bulurdun"; izlenecek.
- Trabzon: Güneş–Ay–Merkür 35° yayılım "aynı kuşakta" (dürüstçe derece söyleniyor, sınırda).
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 26 Aralık 2026

Denenen haritalar (tarih saat il):
- 1991-06-21 04:40 Rize
- 1968-11-09 21:30 Kars
- 2001-04-17 15:05 Muğla
- 1979-01-25 09:45 Sivas

Bulgu: Sivas'ta Tepe noktasındaki cisim tam çizgideyken kule sahnesi "tam
gökyüzünün en tepesinden çizgisinde" yazıyordu (ufuk için yazılmış ek,
Tepe/Dip referansında bozuk Türkçe). Düzeltme: `_ufuk_uzaklik_ifadesi`
Tepe/Dip için "tam gökyüzünün en tepesinde / en dibinde" üretir. Test:
`test_tam_cizgide_ifadesi_tepe_ve_dip_icin_bozuk_ek_uretmez`.

Açık gözlemler:
- Rize 04:40 (Güneş ufkun 3° altında, 10 dk sonra doğacak): meclis sahnesi "o gece üçü birden", kapanış "Rize üstünde gece vardı"; şafak sınırı için "o sabah" eşiği gözden geçirilmeli.
- Sivas: "Mars ile Merkür ... hiçbiri seçilemiyordu" ama Merkür "en yakını" listesinde yok; izlenecek.
- Muğla: "Venüs, Plüton ve Chiron gerileme hareketinde" - 0,33 AU en yakın Venüs, tutarlı.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 27 Aralık 2026

Denenen haritalar (tarih saat il):
- 1983-03-14 06:20 Erzurum
- 1996-08-02 23:50 Antalya
- 1975-10-30 13:35 Samsun
- 2008-05-21 17:55 Gaziantep

Bulgu: Ay dolunayı yeni geçmişken (faz 190-225°, Gaziantep faz ~197°) ek cümle
"her gece biraz daha inceliyordu" diyordu; incelme hilal imgesi, yarı dolu
Ay için yanlış. Düzeltme: bu aralık için "dolunaydan yeni uzaklaşmıştı; her
gece biraz daha küçülüyordu". Test:
`test_dolunaydan_yeni_gecen_ay_inceliyordu_denmez`.

Açık gözlemler:
- Erzurum: Güneş ile Ay ufka 7° arayla yakınken "epey yol vardı" (sınırda, kalıyor).
- Samsun: tam batı çizgisindeki Satürn için "Batmıştı, ufkun altındaydı" biraz kesin.
- Antalya: 190-265° aralığının üst kısmı (225-265°) hâlâ "inceliyordu"; kabul edilebilir.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 28 Aralık 2026

Denenen haritalar (tarih saat il):
- 1989-07-07 03:10 Kayseri
- 2003-11-23 20:40 Denizli
- 1972-02-29 11:15 Diyarbakır
- 2015-09-12 16:30 Eskişehir

Bulgu: Eskişehir'de Güneş–Ay–Merkür meclisi 33° yayılmışken "göğün aynı
kuşağında duruyordu" deniyordu; 25°'yi aşan yayılım için abartı ve "Gökyüzünde
de öyleydiler" ile çelişiyor. Düzeltme: 25°'den geniş yayılımda "göğün geniş
bir kuşağına yayılmışlardı; en uzak ikisinin arası yaklaşık N dereceydi".
Test: `test_25_dereceyi_asan_meclis_ayni_kusakta_denmez`.

Kontrol edildi, hata yok: Kayseri Ay yaşı (faz 45,7°, ~4 gün, Başak 0°) tutarlı.

Açık gözlemler:
- Denizli: Güneş ufkun altında, yeni ay + tutulma anlatısı "gökyüzünün öteki yüzünde" biraz şiirsel ama tutarlı.
- Diyarbakır: kapanış genel ("kimi ufkun altındaydı, kimini gün ışığı örtmüştü"), sınırda.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 29 Aralık 2026

Denenen haritalar (tarih saat il):
- 1992-12-05 05:50 Van
- 1985-06-18 19:25 Trabzon
- 2005-02-08 12:45 Adana
- 1970-09-27 00:30 Konya
- 1991-06-21 04:40 Rize (açık gözlemden yeniden, düzeltme için)

Bulgu: Rize'de yaz şafağında (04:40, Güneş 1. evde, 10 dk sonra doğacak)
açılış "gecesi", meclis "o gece", kapanış "gece vardı" diyordu; `gunun_vakti`
03-04 saatlerini hep "gecesi" sayıyor. Düzeltme: `Baglam._vakit` saat 3-4 ve
Güneş 1. evdeyse "sabahı" döner; açılış artık `_vakit`'i kullanıyor, böylece
açılış/meclis/kapanış tutarlı ("şafak sökmemişti"). Test:
`test_yaz_safagi_03_04_arasi_gece_denmez`.

Kontrol edildi, hata yok: Van/Konya/Adana/Trabzon'da Ay evresi, en yakın gezegen
uzaklığı (Venüs 0,48 AU), meclis yayılımı tutarlı.

Açık gözlemler:
- Van: T-kare orbları geniş (4,9°/5,8°) ama metin bunu belirtmiyor; kabul edilebilir.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 30 Aralık 2026

Denenen haritalar (tarih saat il):
- 1978-04-11 07:15 Malatya
- 1999-01-17 22:05 Edirne
- 1966-08-25 15:40 Sinop
- 2011-11-02 02:25 Hakkari

Bulgu: Sinop'ta havası eksik haritanın başlığı "Havayı Olmayan Ülke" çıkıyordu
(belirtme hâli bu kalıpta bozuk). Düzeltme: `_baslik` iyelikli kalıp kullanır:
"Havası / Toprağı / Ateşi / Suyu Olmayan Ülke" (Su düzensiz). Test:
`test_eksik_element_basligi_iyelikli_kalip_kullanir`.

Açık gözlemler:
- Malatya: kapanış "hiçbiri seçilemiyordu" ama Venüs ufkun 7° üstünde; gün ışığı (şafak sonrası) nedeniyle sınırda.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 31 Aralık 2026

Denenen haritalar (tarih saat il):
- 1983-03-14 09:20 Ordu
- 2001-08-30 23:50 Mardin
- 1975-12-02 13:05 Bolu
- 1996-05-09 17:45 Afyonkarahisar

Bulgu: Afyonkarahisar'da bodrum sahnesinde Neptün ile Uranüs aynı açısal
noktaya yakın ama 6,9° arayla; "tek bir bakışa sığmazdı" abartıydı. Düzeltme:
5–8° arası için "aynı bakışa ancak güçlükle sığardı", 8°'den fazlası aynen
eski cümle. Test: `test_bes_sekiz_derece_uzak_ikinci_cisim_icin_tek_bakisa_sigmazdi_demez`.

Kontrol edildi, hata yok: Mardin T-kare (Güneş–Satürn kare orb 6,8°, CLI yalnızca ilk 8 açıyı listeler), Bolu Mars 0,57 AU (Aralık 1975 karşıtlığı), Ordu element sayımı.

Açık gözlemler:
- Afyonkarahisar: "o dönem boyunca hiç kimse onu göremezdi" (Merkür Güneş'e yakın) biraz garip.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 1 Ocak 2027

Denenen haritalar (tarih saat il):
- 1988-07-14 16:10 Erzurum
- 2003-10-21 21:35 Antalya
- 1979-02-26 06:05 Kastamonu
- 1995-09-03 11:50 Gaziantep

Bulgu: Kastamonu'da Ay–Mars kavuşumu "yan yana oturuyordu" diye anlatılıp
hemen ardından "Yolun iki ucu da yerinden kımıldamadığı için yürümek kolaydı"
diyordu; kavuşumda iki cisim aynı noktadadır, "iki uç" çelişir. Düzeltme:
kavuşumda sonuç cümlesi "İkisi de yerinden kımıldamadığı için…" (geri giden
için "İkisi birlikte / İkisinden biri geriye doğru kayıyordu"). Test:
`test_kavusumda_yolun_iki_ucu_denmez`.

Kontrol edildi, hata yok: Antalya Ay evresi (küçülen hilal) ve yaz saati
(2003-10-21 hâlâ yaz saati), Erzurum Güneş–Ay 7° yeni ay, Gaziantep ilk dördün.

Açık gözlemler:
- Gaziantep kare sahnesi: "Yolların uçları birbirine dönmüyordu" belirsiz.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).

## 2 Ocak 2027

Denenen haritalar (tarih saat il):
- 1972-06-19 04:40 Rize
- 2008-12-05 18:25 Konya
- 1990-03-27 12:30 Van
- 1985-10-08 00:45 Tekirdağ

Bulgu: Rize'de Güneş 12. evde (ufkun üstünde) olduğu hâlde açılış "19 Haziran
1972 gecesi" diyor, kapanış "gündüzdü" diyordu. Düzeltme: `_vakit`, Güneş
ufkun üstündeyken saat "gece" aralığına düşerse "sabahı" (12'den önce) ya da
"akşamı" der. Test: `test_yaz_tanyerinde_gunes_ufkun_ustundeyse_acilis_gecesi_demez`.

Kontrol edildi, hata yok: Konya Güneş–Mars kavuşumu ve gömülü Merkür; Van yeni ay + Ay–Merkür kavuşumu; Tekirdağ son dördün.

Açık gözlemler:
- Van kule sahnesi: Ay "ışığa karışmıştı" ama Ay–Güneş 8° değil, yeni ay: tutarlı.
- Konya: "gündüz de gece de hiçbiri görülemezdi" sahnesi biraz ağır.
- Tekirdağ: "Merkür ile Jüpiter tek bakışa sığmazdı" — bu kez gerçekten uzak, doğru.
- "Kapıyı çalmadan girdin" kalıbı yine her mecliste.
- LLM kıyası yapılmadı (GEMINI_API_KEY yok).
