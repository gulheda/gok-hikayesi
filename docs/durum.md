# Durum

Son güncelleme: 2 Ocak 2027 (yaz tanyerinde Güneş ufkun üstündeyken açılış "gecesi" demiyor)

## Çalışan ve doğrulanmış

**Hesaplama motoru.** Doğum anı → UTC → Julian Day → gezegen konumları →
ev sistemi → açılar. Tarihsel DST kuralları (Türkiye'nin 2016'ya kadarki yaz
saati, 2015'in seçim nedeniyle ertelenen geçişi) ve standart saat öncesi
yerel ortalama saat doğru uygulanıyor. Yaz saatinde hiç yaşanmamış ve iki kez
yaşanmış saatler sessizce kaydırılmak yerine hata olarak bildiriliyor.

**Doğrulama.** 75 test. Ekinoks/gündönümü çıpaları, Einstein referans
haritası, Skyfield + JPL DE440s çapraz kontrolü (en büyük sapma 0,15 açı
saniyesi).

**Geocoding.** 81 il ve 173 yurtdışı büyük şehir (toplam 254 yer; Tokyo, Pekin, Mumbai, São Paulo, Cape Town vb. dahil; Berlin, Londra, Madrid, Roma, Toronto, Sidney vb.; `YURTDISI_SEHIRLER`) çevrimdışı tablodan (ağa çıkmadan), gerisi Nominatim'den. Ülke belirtilip tabloyla uyuşmazsa ("Paris, Texas") Nominatim'e düşer. Sıradaki genişletme: nüfusu yüksek ilçe merkezleri.

**API.** `/saglik`, `/api/harita`, `/api/hikaye`, `/api/seslendir`,
`/api/ses-maliyeti`. Doğrulama hataları 422, yapılandırma eksikliği 503,
yukarı akış arızası 502.

**iOS.** Simülatörde derlenip çalıştırıldı. iOS → backend zinciri uçtan uca
doğrulandı. Doğum haritası çarkı SwiftUI Canvas ile çiziliyor; saat
bilinmiyorsa ev halkası hiç çizilmiyor. İş modeli kararından sonra (bkz.
kararlar.md madde 8) birincil istemci artık web; iOS kodu duruyor ama
öncelik değil.

**Web istemcisi.** `web/index.html` — bağımlılıksız, tek sayfalık form
(yer/tarih/saat/ad), aynı FastAPI uygulaması tarafından statik olarak
sunuluyor. Yerelde uçtan uca test edildi (sunucu ayakta, `/api/hikaye`
çağrısı ve yanıt gösterimi çalışıyor).

**İstek sınırlama.** İki katmanlı: kaynak başına kayan pencere (hikâye için
saatte 5, günde 15; harita için dakikada 30) ve günlük genel tavan (300 istek
veya 25 USD). Genel tavan gerçekleşen maliyeti izler, tahmini değil - hikâye
başına maliyet uzunluğa göre değişir. Aşıldığında `Retry-After` başlıklı 429.

**Erişilebilirlik.** Tüm tipografi Dynamic Type ile ölçekleniyor; hikâye
ekranında ayrıca kullanıcı kontrollü punto (kalıcı). Hareket azaltma ayarı
açıksa yıldızlar sabit, yükleme halkası dönmüyor. Çark ve satırlar VoiceOver
için etiketli. Erişilebilirlik puntolarında saat anahtarı dikey yerleşiyor.

**Uygulama ikonu.** CoreGraphics ile üretiliyor (`backend/tools/ikon-uret.swift`),
asset kataloğunda ve derlenmiş pakette doğrulandı.

**Hikâye kalitesi.** Şablon motoru gece/gündüz farkındalığı kazandı: Güneş ufkun altındaysa anlatı "gündüzdü", "o sabah" demiyor. Günlük inceleme kaydı: [hikaye-kalite-notlari.md](hikaye-kalite-notlari.md). Aynı burçtaki kavuşumlarda konum cümlesi artık tekrar etmiyor ("İkisi de Başak burcunun 12. derecesinde"). Güneş'e gömülü cisim meclis üyesiyse "bir kişi daha vardı" diye ikinci kez anılmıyor. Kapı bölümünde ikinci cisim başka bir açısal noktadaysa (örn. Tepe ve Yükselen) "oradaydı, birkaç adım ötede" denmiyor. Güneş'te kaybolan birden çok cisim artık "tam olarak görünmüyorlardı" gibi anlamsız kalıpla anlatılmıyor. Büyük üçgen sahnesi geçmiş zamanda anlatılıyor. Gündüz kapanışı artık "gökyüzü açıktı ve boştu" gibi hava durumu iddiası kurmuyor.  Kapalı devrede (büyük üçgen) anlatılan cisim çifti "dümdüz yol" sahnesinde ikinci kez anlatılmıyor. "Dümdüz yol" sahnesi artık haritanın en dar açısını değil omurganın seçtiği çiftin açısını anlatıyor; bağlantı cümlesi ("Aynı Merkür bir kez daha…") doğru sahneye bağlanıyor. Daha önce anılmış gerileyen cisim "Bir de X vardı" diye yeniden tanıtılmıyor. "Dümdüz yol" sahnesinde uçlardan biri gerileyense "iki ucu da yerinden kımıldamadığı" denmiyor. Gündüz kapanışı artık "gün ışığı hepsini örttü" demiyor (ufkun altındaki cisimler de var). Yaz şafağında (saat 03-04, Güneş 1. evde) açılış/meclis/kapanış "gece" yerine "sabah/şafak" diyor. Eksik element başlığı artık "Havası/Toprağı/Ateşi/Suyu Olmayan Ülke" (eskiden bozuk "Havayı Olmayan"). Bodrum/kule sahnesinde aynı noktaya yakın ama 5-8° uzak ikinci cisim "tek bir bakışa sığmazdı" yerine "güçlükle sığardı" diye anlatılıyor. Güneş ufkun üstündeyken (ör. Rize yaz 04:40) açılış "gecesi" yerine "sabahı" diyor, kapanışla çelişmiyor.

## Kod hazır, canlı çalıştırılmadı

**Hikâye üretimi (gerçek LLM).** Gemini ücretsiz katmanıyla elle test
edildi (bkz. [hikaye-kalite-notlari.md](hikaye-kalite-notlari.md), 17 Ekim),
sonuçlar umut verici ama az sayıda örnekle. Üretim varsayılanı hâlâ şablon
motoru — ücretsiz, deterministik, günlük rutinle sürekli iyileşiyor.
`ANTHROPIC_API_KEY` hiç denenmedi (bütçe ayrılmadı, 21 Ekim kararı).

**Seslendirme.** TTS anahtarı yok. Parçalama ve maliyet hesabı test edildi;
gerçek ses üretilmedi. Hediye ürünü kararıyla öncelik düşük.

Son: 28 Aralık — Meclis sahnesinde 25°'yi aşan yayılım "aynı kuşağında" diye anlatılmıyor (Eskişehir 16:30).
Önceki: 19 Aralık — Gündüz ufuktaki gezegen için kapanış "gün ışığında seçemezdin" diyor, "tam orada bulurdun" demiyor (Bolu 10:10).
Son: 26 Aralık — Tepe/Dip noktasında tam çizgideki cisim "tam gökyüzünün en tepesinde" diye anlatılıyor (Sivas 09:45).
Önceki: 12 Aralık — Kars: Güneş batmış meclisinde Güneş’ten uzak Mars/Plüton için “seçilemezlerdi” denmiyor.
Önceki: 8 Aralık — Kapı/arka kapıda ufuktan ≥3° uzak (örn. 7,9°) cisim için "ufka yakın bir noktada duruyordu" (Trabzon 05:20).
Önceki: 5 Aralık — Işığa karışan cisim için uzaklık sonrası "tam oradaydı" denmiyor (Muğla 18:25).
Önceki: 4 Aralık — Kapı/arka kapı sahnesinde ufuktan uzak cisim için "tam oradaydı" denmiyor (Mersin 05:05, Aydın 13:35).
Önceki: 3 Aralık — Bodrum sahnesinde dipten uzak cisim için "tam oradaydı" denmiyor (Trabzon 14:05).
Önceki: 2 Aralık — Kapı sahnesinde iki cisim adıyla anılıyor, "ikisi" belirsizliği giderildi (Samsun 11:25).
Önceki: 29 Kasım — Arka kapıda ufuk çizgisindeki cisim için "0,0 derece ötede" denmiyor (Çorum 18:30).
Önceki: 27 Kasım — Gece görünmeyen cisim için "ışığın içinde kaybolmuştu" denmiyor (Gaziantep 20:17).
Önceki: 26 Kasım — Arka kapıda batmış cisim için "tam orada bulurdun" denmiyor (Ordu 09:05).
Önceki: 23 Kasım — Dip noktadaki cisim için "tam orada bulurdun" denmiyor (Van 23:50).
Önceki: 21 Kasım — Geri sahnesi "X ise…" bağlacı düzeltildi (Rize 02:15).
Önceki: 18 Kasım — Güneş ufkun altında ama saat sabahsa kapanış "o sabah" diyor (Çanakkale 07:15).

## Yapılmadı

- Ses dosyası depolama (S3/R2) — hediye ürününde gerekmeyebilir, TTS
  açılmadıkça anlamsız
- KVKK/gizlilik metni: taslak yazıldı ([docs/hukuk/](hukuk/gizlilik-aydinlatma-taslagi.md)),
  avukat incelemesi hâlâ yapılmadı. "Eğlence amaçlıdır" ibaresi artık
  `/api/hikaye` yanıtının `uyari` alanında gerçekten dönüyor (21 Ekim).
- Kapalı beta / gerçek kullanıcı testi

**Veri kalıcılığı artık ihtiyaç değil:** iş modeli "tek seferlik hediye
ürünü" olarak karara bağlandı (hesap yok, geçmiş saklanmıyor) — bkz.
kararlar.md madde 8. Mimari zaten buna uygundu, ekstra iş gerekmedi.

## Sıradaki en değerli üç iş

1. **Deploy'u fiilen yap.** Kod hazır ([DEPLOY.md](../DEPLOY.md), Dockerfile
   yerelde uçtan uca test edildi) — eksik olan tek şey bir Railway/Render
   hesabı açıp GitHub reponu bağlamak. Bu olmadan ne web sayfası ne iOS
   uygulaması gerçek bir adrese sahip olur.
2. **Hikâye kalitesini daha fazla örnekle gözle.** Şablon motoru her gün
   iyileşiyor (bkz. hikaye-kalite-notlari.md); Gemini kıyası tek seferlik
   kaldı. İkisi arasında üretimde hangisinin varsayılan olacağına
   (`LLM_SAGLAYICI`) daha fazla örnekten sonra karar vermek gerekiyor.
3. **KVKK metnini bir avukata gösterip kapalı betaya çık.** Kod tarafı
   artık buna hazır (web istemcisi var, uyarı metni API'de); eksik olan
   hukuki onay ve gerçek kullanıcıya açmak.

## Sınırlama ayarları

Hepsi ortam değişkeniyle değiştirilebilir; varsayılanlar tek kişilik bir
kapalı beta için seçildi.

| Değişken | Varsayılan | Ne yapar |
|---|---|---|
| `HIKAYE_SAATLIK_LIMIT` | 5 | Kaynak başına saatlik hikâye |
| `HIKAYE_GUNLUK_LIMIT` | 15 | Kaynak başına günlük hikâye |
| `HARITA_DAKIKALIK_LIMIT` | 30 | Kaynak başına dakikalık harita |
| `GUNLUK_TOPLAM_ISTEK` | 300 | Günlük genel istek tavanı |
| `GUNLUK_TOPLAM_USD` | 25 | Günlük genel harcama tavanı |
| `PROXY_ARKASINDA` | kapalı | Vekil arkasındaysa `X-Forwarded-For` okunur |

`PROXY_ARKASINDA` **yalnızca** güvenilen bir vekil sunucunun arkasındayken
açılmalı. Doğrudan internete açık bir sunucuda açılırsa herkes bu başlığı
uydurup kaynak başına sınırı tamamen atlayabilir.
- 10 Kasım: ikili element beraberliğinde ülke sahnesi tek maddeyi baskın göstermiyor (Van).
- 11 Kasım: geniş yayılımlı (>12°) meclis sahnesi "aynı dar diliminde" demiyor, yayılımı söylüyor (Muğla).
- 12 Kasım: zincir bağlantı cümlesi ("X yine oradaydı") yalnızca X yeni sahnede de anılıyorsa ekleniyor (Erzurum).
- 16 Kasım: Güneş ufkun altındayken meclis cümlesi özne uyumlu ("hepsi ... duruyordu") (Hatay).

- 19 Kasım 2026: ufuk cümlesinden yüksek ekliptik enlemli cisimler (Plüton vb.) çıkarıldı; test eklendi.
- 20 Kasım 2026: gömülü cisim önceki sahnede 'X de oradaydı' diye anıldıysa 'bir kişi daha vardı' sahnesi atlanıyor (Sivas); test eklendi.
- 22 Kasım 2026: kule sahnesinde Güneş ışığında kaybolan cisim (yeni ay vb.) için 'tam orada bulurdun' yerine 'seçemezdin ama haritada oradaydı' deniyor (Giresun); test eklendi.
- 17 Aralık 2026: bodrum sahnesi kapanışı dipten ≥3° uzak cisim için 'hemen yanında' demiyor, 'çevresinde' diyor (Malatya); test eklendi.
- 20 Aralık: gündüz kulede Venüs için 'bulurdun' çelişkisi giderildi (test eklendi).

Son: 21 Aralık — Kapı sahnesinde aynı noktaya yakın ama 5°'den uzak ikinci cisim "birkaç adım ötede" diye anlatılmıyor (Edirne 18:55).
- 25 Aralık 2026: kapı sahnesinde 5°'den uzak iki cisim için 'hangisinin yol gösterdiğini ayıramadın' yerine ayrı kapanış (Mardin); test eklendi.
- 1 Ocak 2027: yol sahnesinde kavuşum için 'yolun iki ucu' çelişkisi giderildi, 'İkisi de yerinden kımıldamadığı için…' deniyor (Kastamonu 06:05); test eklendi.
