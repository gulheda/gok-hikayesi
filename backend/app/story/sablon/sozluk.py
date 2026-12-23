"""Şablon motorunun içerik sözlüğü.

Buradaki her madde elle yazılmış Türkçe metindir; dışarıdan hiçbir dil
modeli çağrılmaz.

Tasarımın tek kuralı şu: **hiçbir parça doğrudan burç adına bağlanmaz.**
"Güneş Yengeç'te olduğu için duygusalsın" cümlesi aynı burçtaki yüz
milyonlarca insan için de geçerlidir, yani kişiselleştirme taklididir.
Bunun yerine burçlar birer MEKÂN, gezegenler birer KARAKTER olarak
tanımlanıyor; hikâyenin kendisi ise haritanın ender yapılarından
(bkz. story/signature.py) kuruluyor. Aynı burç iki farklı haritada aynı
mekâna açılır ama o mekânda olan şey farklıdır.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class Karakter:
    """Bir gök cisminin kurgu evrenindeki karşılığı.

    Fiiller çekimli biçimleriyle saklanıyor. Türkçe fiil çekimini kod
    üzerinden üretmek (kip, kişi, olumsuzluk, ünlü uyumu) ayrı bir iş ve
    hataya çok açık; anlatıda ihtiyaç duyulan iki biçimi elle yazmak hem
    daha güvenli hem daha doğal.
    """

    unvan: str          # anlatıda kullanılan ad
    rol: str            # ne yapan biri
    fiil: str           # geniş zaman: "yönetir"
    fiil_anlati: str    # anlatı geçmişi: "yönetirdi"
    yalnizken: str
    gerilerken: str


KARAKTERLER: Dict[str, Karakter] = {
    "Sun": Karakter(
        unvan="Güneş",
        rol="ülkenin adını taşıyan, doğrudan bakılamayan kişi",
        fiil="yönetir",
        fiil_anlati="yönetirdi",
        yalnizken="kimseye danışmadan karar verirdi, çünkü danışacak kimsesi yoktu",
        gerilerken="",
    ),
    "Moon": Karakter(
        unvan="Ay",
        rol="gelenin yüzüne bakan, her ay biçim değiştiren kişi",
        fiil="izler",
        fiil_anlati="izlerdi",
        yalnizken="baktığı şeyi kimseye anlatmazdı",
        gerilerken="",
    ),
    "Mercury": Karakter(
        unvan="Merkür",
        rol="haber taşıyan, cümlelerini hep birine bitirten kişi",
        fiil="taşır",
        fiil_anlati="taşırdı",
        yalnizken="taşıdığı haberi verecek kimse bulamazdı",
        gerilerken="götürdüğü haberi yolun yarısından geri getirirdi",
    ),
    "Venus": Karakter(
        unvan="Venüs",
        rol="neyin saklanmaya değer olduğuna karar veren kişi",
        fiil="seçer",
        fiil_anlati="seçerdi",
        yalnizken="seçtiklerini kendine saklardı",
        gerilerken="bir kez verdiği kararı sessizce geri alırdı",
    ),
    "Mars": Karakter(
        unvan="Mars",
        rol="beklemeyen, kapıyı çalmadan giren kişi",
        fiil="gelir",
        fiil_anlati="gelirdi",
        yalnizken="geldiği yerde kimseyi bulamazdı",
        gerilerken="vardığı yerden geri dönerdi, ama neden döndüğünü söylemezdi",
    ),
    "Jupiter": Karakter(
        unvan="Jüpiter",
        rol="ülkenin büyüklüğünden yüksek sesle söz eden kişi",
        fiil="anlatır",
        fiil_anlati="anlatırdı",
        yalnizken="anlattığını doğrulayacak kimse yoktu",
        gerilerken="anlattığı ülkeye kendi de inanmamaya başlardı",
    ),
    "Saturn": Karakter(
        unvan="Satürn",
        rol="sayan, ölçen ve gerektiğinde hayır diyen kişi",
        fiil="sayar",
        fiil_anlati="sayardı",
        yalnizken="saydığı şeyi kimseye bildirmezdi",
        gerilerken="verdiği sözün süresini uzatırdı",
    ),
    "Uranus": Karakter(
        unvan="Uranüs",
        rol="kurulu düzeni sebepsiz bozan kişi",
        fiil="bozar",
        fiil_anlati="bozardı",
        yalnizken="bozacak bir düzen bulamazdı",
        gerilerken="bir kez kurduğu düzene her dönüşünde başka bir yerden girerdi",
    ),
    "Neptune": Karakter(
        unvan="Neptün",
        rol="sınırları belirsiz, uzaktan bakınca başka görünen kişi",
        fiil="dağılır",
        fiil_anlati="dağılırdı",
        yalnizken="kimse onun orada olduğundan emin olamazdı",
        gerilerken="her sabah aynı işe başlar, her akşam biraz geriden bırakırdı",
    ),
    "Pluto": Karakter(
        unvan="Plüton",
        rol="her şeyi parçalarına ayırıp yeniden kuran kişi",
        fiil="söker",
        fiil_anlati="sökerdi",
        yalnizken="söktüğü şeyi yeniden kuracak kimsesi yoktu",
        gerilerken="bitirmeden bırakır ve bir öncekine dönerdi",
    ),
}


@dataclass(frozen=True)
class Mekan:
    """Bir burcun kurgu evrenindeki coğrafi karşılığı.

    `iyelikli`, adın zaten üçüncü tekil iyelik eki taşıyıp taşımadığını
    söyler ('gelgit kıyısı' taşır, 'meydan' taşımaz). Bulunma eki bu ikisine
    farklı ekleniyor; işaret olmadan 'kıyısısında' gibi bozuk biçimler çıkar.
    """

    ad: str
    nitelik: str
    iyelikli: bool = False


# Burçlar mekândır. Aynı mekân farklı haritalarda aynı görünür; orada
# olan şey farklıdır. Bu yüzden mekân tanımları kişilik değil, coğrafyadır.
MEKANLAR: Dict[int, Mekan] = {
    0:  Mekan("yeni açılmış yol", "kimsenin iki kez geçmediği"),
    1:  Mekan("taş ocağı", "her şeyin ağır olduğu, yerinden oynatılmasının güç olduğu", True),
    2:  Mekan("iki nehrin ayrıldığı çatal", "hangi kolun nereye gittiğinin bilinmediği"),
    3:  Mekan("gelgit kıyısı", "sınırın günde iki kez yer değiştirdiği", True),
    4:  Mekan("meydan", "herkesin birbirini gördüğü, gölgenin az olduğu"),
    5:  Mekan("ölçülmüş tarla", "her sıranın sayıldığı, fazlalığın ayıklandığı"),
    6:  Mekan("köprü", "iki yakanın da eşit ağırlıkta olması gereken"),
    7:  Mekan("derin su", "dibinin görünmediği, altında ne olduğu bilinmeyen"),
    8:  Mekan("dağ geçidi", "ötesinin merak edildiği, dönüşü zor olan", True),
    9:  Mekan("sarp yamaç", "yukarı çıkmanın uzun sürdüğü, düşmenin kısa olduğu"),
    10: Mekan("rüzgârlı düzlük", "hiçbir şeyin uzun süre aynı yerde durmadığı"),
    11: Mekan("sisli göl", "kıyının nerede bittiğinin belli olmadığı"),
}


# Elementler ülkenin yapıldığı maddedir.
ELEMENT_MADDESI: Dict[str, Tuple[str, str]] = {
    "Ateş":   ("ışık", "çabuk yanar ve çabuk söner"),
    "Toprak": ("taş",  "ağırdır ve yerinden oynamaz"),
    "Hava":   ("söz",  "elle tutulmaz ama duyulur"),
    "Su":     ("akış", "hep aynı yataktan geçer ama hiç aynı değildir"),
}

# Eksik element, motorun elindeki en güçlü malzeme: ülkenin sahip OLMADIĞI
# şey. Her element için ne eksikliğinin ne demek olduğu ayrı yazıldı.
EKSIK_ELEMENT: Dict[str, List[str]] = {
    "Ateş": [
        "Ülkede hiç ateş yoktu. Bu, hiçbir şeyin kendiliğinden başlamadığı "
        "anlamına geliyordu; her hareket birinin onu itmesiyle olurdu.",
        "Ateşin hiç payı yoktu bu ülkede. Işık dışarıdan gelirdi ve geldiği "
        "kadar kalırdı.",
    ],
    "Toprak": [
        "Bütün ülkede tek bir taş yoktu. Tek bir tarla, tek bir temel, tek "
        "bir duran şey. Yollar vardı ama yolların altında zemin yoktu.",
        "Toprak hiç bulunmuyordu. Bu yüzden hiçbir yapı iki kez aynı yerde "
        "kurulamadı; kurulan her şey biraz kayardı.",
    ],
    "Hava": [
        "Ülkede söz yoktu. Anlaşmalar konuşularak değil, yapılarak kurulurdu; "
        "bu yüzden yanlış anlaşılmalar hiç düzeltilemezdi.",
        "Havanın hiç payı yoktu. İki kişi arasındaki mesafe kelimeyle değil, "
        "yalnızca adımla kapanırdı.",
    ],
    "Su": [
        "Ülkede akış yoktu. Hiçbir şey kendiliğinden bir yerden bir yere "
        "gitmezdi; her taşıma birinin sırtındaydı.",
        "Suyun hiç payı yoktu. Geçmiş biriktirilemiyordu, çünkü biriktirecek "
        "bir yatak yoktu.",
    ],
}


# Açı türlerinin iki karakter arasındaki ilişkiye çevrilmesi.
ACI_ILISKISI: Dict[str, List[str]] = {
    "conjunction": [
        "{a} ile {b} yan yana oturuyordu, o kadar yakın ki biri cümleye "
        "başladığında öteki bitiriyordu; hangisinin ne söylediğini kimse ayıramazdı",
        "{a} ile {b} birbirinden ayrılmıyordu. İkisini ayrı ayrı çağıran "
        "olmadı, çünkü ayrı ayrı gelmezlerdi",
    ],
    "trine": [
        "{a} ile {b} arasında kimsenin çekmediği düz bir hat vardı ve o hat "
        "hiç eğrilmedi",
        "{a} ile {b} hiç buluşmadılar. Buluşmalarına gerek yoktu; aralarındaki "
        "yol zaten açıktı",
    ],
    "sextile": [
        "{a} ile {b} birbirini uzaktan tanırdı; biri bir şey isteyince öteki "
        "duyardı ama koşarak gelmezdi",
        "{a} ile {b} arasında ince bir bağ vardı, kullanıldıkça güçlenen türden",
    ],
    "square": [
        "{a} ile {b} aynı anda haklı olamazdı ve ikisi de bunu biliyordu",
        "{a} ile {b} her karşılaşmada birbirini yavaşlattı. Bu yavaşlama "
        "ülkenin tek freniydi",
    ],
    "opposition": [
        "{a} ile {b} ülkenin iki ucunda dururdu ve biri konuşurken öteki susardı",
        "{a} ile {b} birbirini görmeden aynı şeye bakıyordu, ters yönlerden",
    ],
}


@dataclass(frozen=True)
class AcisalNokta:
    """Bir açısal noktanın kurgudaki karşılığı ve ona uyan eylem.

    Fiil ayrı tutuluyor çünkü mekân değişince eylem de değişir: kapı
    açılır ama kule açılmaz, çıkılır. Tek bir fiili bütün mekânlara
    uygulamak "kuleyi sen açtın" gibi bozuk cümleler üretiyordu.
    """

    ad: str
    varis: str      # tam cümle: "Onu sen açtın", "Oraya sen çıktın"
    ikinci: str     # ikinci cümlede kullanılan biçim
    referans: str   # gökyüzünde neye göre ölçüldüğü

    # `varis` tam cümle olarak saklanıyor çünkü edat fiile bağlı:
    # kapı AÇILIR (onu), kuleye ÇIKILIR (oraya). Edatı sabitleyip fiili
    # değiştirmek "oraya sen açtın" gibi bozuk cümleler üretiyordu.


# `referans` alanı astronomik doğruluk için: Yükselen ve Batan ufuk
# üzerindedir, ama Tepe noktası ufuk değil gökyüzünün en yüksek yeridir.
# Hepsine "ufuktan şu kadar ötede" demek metni yanlış hale getirir.
ACISAL_NOKTA_ADI: Dict[str, AcisalNokta] = {
    "Yükselen": AcisalNokta("kapı", "Onu sen açtın", "içeriden açan olmadı",
                            "doğu ufkundan"),
    "Tepe noktası": AcisalNokta("kule", "Oraya sen çıktın",
                                "merdiveni gösteren olmadı",
                                "gökyüzünün en tepesinden"),
    "Batan": AcisalNokta("arka kapı", "Onu sen buldun",
                         "kimse yerini söylemedi", "batı ufkundan"),
    "Dip nokta": AcisalNokta("bodrum", "Oraya sen indin",
                             "ışığı yakan olmadı", "gökyüzünün en dibinden"),
}


KAPANISLAR: List[str] = [
    "O gün, {yer} üstünde, bunların hiçbiri seçilemiyordu; kimi ufkun "
    "altındaydı, kimini gün ışığı örtmüştü. Ama diziliş oradaydı ve bir daha "
    "hiç aynı olmayacaktı.",
    "Bu ülke o gün kuruldu ve kurulduğu gibi kaldı. Gök bir daha aynı "
    "biçimde dizilmedi; dizilseydi bile aynı yerden bakan kimse olmayacaktı.",
    "{yer} üstünde gündüzdü ve hiçbiri seçilemiyordu; kimi ufkun altındaydı, "
    "kimini gün ışığı örtmüştü. Görünmemeleri, olmadıkları anlamına "
    "gelmiyordu.",
]

# Güneş ufkun altındayken "gündüzdü, hiçbiri görünmüyordu" demek yanlış olur:
# gece gezegenler görünür. Gece doğanlar için ayrı kapanışlar.
KAPANISLAR_GECE: List[str] = [
    "O gece, {yer} üstünde, bunların bir kısmı ufkun altındaydı ve "
    "görünmüyordu. Ama diziliş oradaydı ve bir daha hiç aynı olmayacaktı.",
    "Bu ülke o gece kuruldu ve kurulduğu gibi kaldı. Gök bir daha aynı "
    "biçimde dizilmedi; dizilseydi bile aynı yerden bakan kimse olmayacaktı.",
    "{yer} üstünde gece vardı; bunlardan bazılarını gökte bulabilirdin, "
    "bazılarını bulamazdın. Bulamaman, olmadıkları anlamına gelmiyordu.",
]

# Doğum saati bilinmiyorsa Güneş'in nerede olduğu da bilinmez; görünürlük
# hakkında hiçbir iddia kurulmaz.
KAPANISLAR_BELIRSIZ: List[str] = [
    "Bu ülke o gün kuruldu ve kurulduğu gibi kaldı. Gök bir daha aynı "
    "biçimde dizilmedi; dizilseydi bile aynı yerden bakan kimse olmayacaktı.",
    "O gün, {yer} üstünde, diziliş yerini aldı ve bir daha hiç aynı "
    "olmayacaktı.",
]
