---
doc_id: yk_erken_kapama_v1_5
doc_family: yk_erken_kapama
title: Erken Kapama ve Ara Ödeme Uygulaması
type: procedure
source: synthetic
company: Yurtkale Finansman A.Ş. (kurgusal)
version: 1.5
effective_date: 2025-07-01
owner: Müşteri Operasyonları
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Erken Kapama ve Ara Ödeme Uygulaması

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Yurtkale Finansman A.Ş. müşterilerinin erken kapama ve ara ödeme taleplerinin alınması, değerlendirilmesi, hesaplanması, onaylanması, tahsili ve kapama sonrası teminat işlemlerinin tek bir standart akış içinde yürütülmesini sağlamaktır.

Bu prosedür; taşıt finansmanı ve dayanıklı tüketim malı finansmanı sözleşmelerinden doğan borçların tamamının vadesinden önce kapatılması ile kısmi ara ödeme taleplerinin işlenmesine ilişkin tüm iç süreçleri kapsar. Bayi kanalıyla açılmış sözleşmelerde bayi üzerinden iletilen talepler de bu prosedüre tabidir.

Erken ödemede yapılacak indirim ve erken ödeme tazminatına ilişkin esaslar 6502 sayılı Kanun ve ilgili mevzuat hükümlerine göre uygulanır; bu prosedür yalnızca söz konusu hükümlerin iç iş akışına yansıtılmasını düzenler. Finansal kiralama işlemleri şirketin faaliyet kapsamında bulunmadığından bu prosedürün dışındadır.

## 2. Tanımlar

- **Erken kapama:** Müşterinin, sözleşmede öngörülen vade sonunu beklemeksizin kalan borcunun tamamını tek seferde ödeyerek sözleşmeyi sonlandırmasıdır.
- **Ara ödeme:** Müşterinin, kalan anapara bakiyesinin bir kısmını taksit tarihleri dışında veya taksit tarihiyle birlikte ek ödeme olarak kapatmasıdır.
- **Kalan anapara bakiyesi:** Talep tarihi itibarıyla TahsilatPlus sisteminde kayıtlı, tahsil edilmiş taksitler düşüldükten sonra kalan anapara tutarıdır.
- **Kapama simülasyonu:** TahsilatPlus üzerinde çalıştırılan, kalan anapara bakiyesi, vadesi gelmiş taksitler, ilgili mevzuat gereği hesaplanan indirim ve tazminat ile işlem ücretini tek bir kapama tutarında birleştiren hesaplama adımıdır.
- **Vade kısaltma:** Ara ödeme sonrasında taksit tutarı korunarak kalan vadenin kısaltılması seçeneğidir.
- **Taksit azaltma:** Ara ödeme sonrasında vade sonu korunarak kalan taksit tutarlarının azaltılması seçeneğidir.
- **Rehin:** Finansman konusu mal üzerinde sözleşme gereği tesis edilen ve «Teminat ve Sigorta Yönergesi» kapsamında yönetilen teminattır.
- **BayiNet:** Anlaşmalı bayilerin başvuru ve işlem ilettiği bayi portalıdır.
- **TahsilatPlus:** Tahsilat, ödeme planı ve borç bakiyesi işlemlerinin yürütüldüğü şirket içi sistemdir.
- **İş günü:** Ankara'da resmî tatil olmayan pazartesi–cuma günleridir.

## 3. Talep Kanalları ve Başvuru

### 3.1 Talep kanalları

Erken kapama ve ara ödeme talepleri aşağıdaki kanallardan alınır:

| Kanal | Kapsam | Kayıt yeri |
|---|---|---|
| Yurtkale Mobil | Tüm bireysel müşteriler; erken kapama ve ara ödeme | TahsilatPlus talep kaydı |
| BayiNet | Yalnızca bayi kanalıyla açılmış sözleşmeler | BayiNet talep modülü |
| Müşteri İletişim Merkezi | Tüm müşteriler; sözlü talep | Çağrı kaydı + TahsilatPlus |
| Yazılı başvuru | Islak imzalı dilekçe veya erkenkapama@yurtkalefinans.example adresine e-posta | Müşteri Operasyonları evrak kaydı |

Yurtkale Mobil ve BayiNet üzerinden iletilen talepler sistem tarafından otomatik olarak TahsilatPlus'a aktarılır. Diğer kanallardan gelen talepler, Müşteri Operasyonları uzmanı tarafından aynı gün içinde sisteme kaydedilir.

### 3.2 Talebin içeriği ve istenen belgeler

Talebin geçerli sayılması için aşağıdaki bilgiler aranır:

- Sözleşme numarası ve müşteri numarası
- Talep türü (erken kapama / ara ödeme)
- Ara ödemelerde ödeme tutarı ve tercih edilen seçenek (vade kısaltma veya taksit azaltma)
- Ödemenin yapılacağı hesap veya kanal bilgisi

Yazılı başvurularda ayrıca EK-01 Erken Kapama Talep Formu veya EK-02 Ara Ödeme Talep Formu'nun imzalı olarak iletilmesi zorunludur. Vekil aracılığıyla yapılan başvurularda noter onaylı vekâletname istenir.

### 3.3 Kimlik doğrulama

Yurtkale Mobil üzerinden gelen taleplerde SMS doğrulama kodu ile kimlik doğrulaması yapılır. Müşteri İletişim Merkezi'nden gelen taleplerde çağrı, sözleşmede kayıtlı telefon numarasından alınmalı ve güvenlik sorusu ile doğrulama yapılmalıdır. Bu koşulları taşımayan talepler işleme alınmaz; müşteri yazılı başvuruya yönlendirilir.

## 4. Erken Kapama Tutarının Hesaplanması

### 4.1 Hesaplama adımları

Erken kapama tutarı aşağıdaki sırayla hesaplanır:

1. Talep tarihi itibarıyla kalan anapara bakiyesi TahsilatPlus'tan alınır.
2. Vadesi gelmiş ve ödenmemiş taksit tutarları ile varsa gecikme tutarları bakiyeye eklenir.
3. İlgili mevzuat hükümleri uyarınca erken ödeme nedeniyle yapılacak indirim hesaplanır ve tutardan düşülür.
4. İlgili mevzuatın öngördüğü hâllerde erken ödeme tazminatı hesaplanır ve tutara eklenir.
5. «Ücret ve Masraf Tablosu»nda yer alan erken kapama işlem ücreti tutara eklenir.
6. Kapama simülasyonu çalıştırılır ve nihai kapama tutarı ile son ödeme tarihi belirlenir.

Hesaplamada kullanılan tüm girdiler ve simülasyon çıktısı TahsilatPlus'ta işlem kaydına bağlanır. Hesaplama adımlarının manuel olarak değiştirilmesi, ara toplamların düzeltilmesi veya simülasyon dışında tutar belirlenmesi yasaktır.

### 4.2 Kontrol ve onay

Hesaplanan tutar, işlemi yapan uzman dışında bir Müşteri Operasyonları uzmanı tarafından kontrol edilir (dört göz kontrolü). Onay yetkileri 7'nci bölümdeki tabloya göre uygulanır. Kontrol sonucunda tutar veya son ödeme tarihinde farklılık tespit edilirse işlem, onay verilmeden önce yeniden simüle edilir.

### 4.3 Teklifin bildirilmesi ve geçerliliği

Kapama tutarı müşteriye Yurtkale Mobil bildirimi, SMS veya e-posta yoluyla yazılı olarak bildirilir. Bildirilen tutar ve son ödeme tarihi 2 iş günü geçerlidir. Bu süre içinde ödeme yapılmazsa talep kapanır; müşterinin yeniden talep etmesi hâlinde hesaplama güncel bakiye üzerinden tekrarlanır.

## 5. Ara Ödeme

### 5.1 Asgari tutar ve sınırlar

Ara ödeme taleplerinde şirket içi asgari tutar 5.000 TL'dir. Bu tutarın altındaki talepler işleme alınmaz. Ara ödeme tutarı kalan anapara bakiyesine eşit veya bu bakiyeden yüksek olamaz; bu durumdaki talepler erken kapama olarak değerlendirilir ve 4'üncü bölümdeki adımlar uygulanır.

Aynı sözleşme için bir takvim yılı içinde en fazla altı ara ödeme işlemi yapılabilir. Bu sınıra ulaşılması hâlinde sonraki talepler, Müşteri Operasyonları takım liderinin değerlendirmesine sunulur.

Vadesi gelmiş ödenmemiş taksit bulunan sözleşmelerde ara ödeme tutarı öncelikle gecikmiş taksitlere mahsup edilir; kalan kısım anapara bakiyesinden düşülür.

### 5.2 Vade kısaltma ve taksit azaltma

Müşteri, ara ödeme talebinde vade kısaltma veya taksit azaltma seçeneklerinden birini seçer. Seçim belirtilmezse vade kısaltma uygulanır ve bu durum müşteriye bildirilir.

- **Vade kısaltma:** Taksit tutarı değişmez; kalan taksit sayısı, yapılan ara ödeme oranında azaltılır. Son taksit tutarı kalan bakiyeye göre yeniden belirlenir.
- **Taksit azaltma:** Vade sonu değişmez; kalan taksit tutarları, kalan anapara bakiyesi yeniden dağıtılarak azaltılır.

Ara ödeme sonrasında ödeme planı TahsilatPlus tarafından otomatik olarak güncellenir. Yeni plan, EK-03 Ödeme Planı Değişiklik Bildirimi ile müşteriye iletilir ve Yurtkale Mobil üzerinden görüntülenebilir hâle getirilir.

### 5.3 Ödeme ve mahsup

Ara ödeme tutarı, bildirilen son ödeme tarihine kadar TahsilatPlus'a kayıtlı kanallardan tahsil edilir. Ödemenin sisteme yansımadığı durumlarda mahsup yapılmaz; müşteriden dekont talep edilir ve kontrol sonrası işlem tamamlanır.

## 6. İşlem Süreleri

| İşlem adımı | Süre |
|---|---|
| Yurtkale Mobil / BayiNet talebinde otomatik hesaplama | Anında |
| Manuel kanallardan gelen talebin sisteme kaydı | Aynı iş günü içinde |
| Kapama tutarının hesaplanması ve müşteriye bildirimi | Talebin kaydından itibaren 1 iş günü |
| Bildirilen tutarın geçerlilik süresi | 2 iş günü |
| Tahsil edilen ödemenin TahsilatPlus'a yansıması | Saat 16.00'a kadar yapılan ödemelerde aynı gün, sonrasında takip eden iş günü |
| Ara ödeme sonrası güncel ödeme planının bildirilmesi | Ödemenin yansımasından itibaren 2 iş günü |
| Kapama sonrası rehin kaldırma işlemlerinin başlatılması | Kapamanın kesinleşmesinden itibaren 3 iş günü |

## 7. Onay Yetkileri

| İşlem | Tutar aralığı | Onay yetkisi |
|---|---|---|
| Erken kapama hesaplaması | 250.000 TL'ye kadar | Müşteri Operasyonları uzmanı (dört göz kontrolü ile) |
| Erken kapama hesaplaması | 250.000 TL – 1.000.000 TL | Müşteri Operasyonları takım lideri |
| Erken kapama hesaplaması | 1.000.000 TL üzeri | Müşteri Operasyonları yöneticisi |
| Ara ödeme | 100.000 TL'ye kadar | Müşteri Operasyonları uzmanı |
| Ara ödeme | 100.000 TL üzeri | Müşteri Operasyonları takım lideri |
| Yıllık ara ödeme sınırı aşımı | Tutardan bağımsız | Müşteri Operasyonları takım lideri |

Onay yetkisi devredilemez; yetkili personelin izinli olması hâlinde onay, bir üst yetkili tarafından verilir.

## 8. Kapama Sonrası İşlemler ve Rehnin Kaldırılması

Erken kapama tutarının tamamının tahsil edilmesi ve TahsilatPlus'ta kapama kaydının oluşmasıyla sözleşme kapanır. Müşteriye kapama bilgilendirmesi ve borç kapama yazısı 1 iş günü içinde iletilir.

Kapama sonrasında rehnin kaldırılmasına ilişkin işlemler «Teminat ve Sigorta Yönergesi» hükümlerine göre yürütülür. Müşteri Operasyonları birimi, kapamanın kesinleşmesinden itibaren 3 iş günü içinde rehin kaldırma yazışmasını başlatır ve ilgili trafik tescil kuruluşuna veya ilgili kuruma gönderilmek üzere hazırlar. Rehnin kaldırılmasına ilişkin müşteriden talep edilecek belgeler ve işlem adımları anılan yönergede düzenlenmiştir.

Rehin kaldırma sürecinin her adımı TahsilatPlus'ta "Teminat İşlemleri" başlığı altında kayıt altına alınır; müşteriye yapılan bildirimler de bu kayda işlenir.

## 9. Ücretler

Erken kapama ve ara ödeme işlemlerinde uygulanacak ücretler «Ücret ve Masraf Tablosu»nda belirtilen tutarlar üzerinden tahsil edilir. Tabloda yer almayan bir kalem için ücret tahsil edilemez. Ücret muafiyeti veya indirimi ancak Müşteri Operasyonları yöneticisinin yazılı onayıyla verilebilir ve gerekçesi işlem kaydına eklenir.

## 10. Kayıt, Raporlama ve Denetim

Erken kapama ve ara ödeme işlemlerine ilişkin tüm talep, hesaplama, onay, tahsilat ve bildirim kayıtları TahsilatPlus'ta saklanır ve ilgili mevzuatta öngörülen saklama süresi boyunca muhafaza edilir.

Müşteri Operasyonları birimi, her ayın ilk 5 iş günü içinde önceki aya ait erken kapama ve ara ödeme işlemlerini; talep sayısı, ortalama işlem süresi, onay yetkisi dağılımı ve süre aşımları başlıklarında raporlayarak Müşteri Operasyonları yöneticisine sunar. Süre aşımı tespit edilen işlemler için gerekçe açıklaması rapora eklenir.

İç Denetim birimi, bu prosedür kapsamındaki işlemleri yılda en az bir kez örnekleme yöntemiyle inceler; tespit edilen uygunsuzluklar Müşteri Operasyonları birimine yazılı olarak bildirilir ve 10 iş günü içinde düzeltici faaliyet planı istenir.

## 11. Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 1.5 | 01.07.2025 | Ara ödeme seçeneklerinin tanımlanması, onay yetkisi tablosunun güncellenmesi, rehin kaldırma süresinin eklenmesi |
| 1.4 | 15.01.2025 | Talep kanallarının ve kimlik doğrulama adımlarının düzenlenmesi |
| 1.3 | 03.06.2024 | Kapama simülasyonu ve dört göz kontrolü uygulamasının eklenmesi |
