---
doc_id: mk_kimlik_v4_1
doc_family: mk_kimlik
title: Kimlik Doğrulama ve Hesap Seviyeleri Prosedürü
type: procedure
source: synthetic
company: Mavikanat Ödeme ve Elektronik Para A.Ş. (kurgusal)
version: 4.1
effective_date: 2025-12-01
owner: Uyum Birimi
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Kimlik Doğrulama ve Hesap Seviyeleri Prosedürü

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Mavikanat Ödeme ve Elektronik Para A.Ş. bünyesinde açılan elektronik para hesaplarının seviyelendirilmesine, kullanıcı kimliğinin doğrulanmasına, doğrulama kapsamında istenecek bilgi ve belgelere, iç sonuçlanma sürelerine ve seviye değişikliklerine ilişkin usul ve esasları belirlemektir.

Bu prosedür; Mavikanat Cüzdan üzerinden hesap açan gerçek kişi kullanıcıları, MaviKart hamillerini, MaviPOS Panel üzerinden üye işyeri başvurusunda bulunan gerçek ve tüzel kişileri ve doğrulama sürecinde görev alan tüm çalışanları kapsar. Hesap seviyelerine ilişkin yasal bakiye ve işlem sınırları ile yükümlülükler yalnızca ilgili mevzuat kapsamında uygulanır; bu prosedürde yalnızca şirket içi süreçler, yetkiler ve iç limitler düzenlenmiştir.

Hesabın açılmasından sonraki kullanım esasları bakımından «Elektronik Para Hesabı Kullanım Koşulları» belgesi esas alınır.

## 2. Tanımlar

- **Hesap Seviyesi:** Kullanıcının doğrulanmışlık düzeyine göre erişebildiği hizmetleri belirleyen temel, doğrulanmış ve kurumsal seviyelerden her biri.
- **Temel Seviye:** Yalnızca sınırlı hizmetlere erişim sağlayan, kimlik doğrulaması tamamlanmamış kullanıcı seviyesi.
- **Doğrulanmış Seviye:** Kimlik doğrulaması tamamlanmış gerçek kişi kullanıcı seviyesi.
- **Kurumsal Seviye:** Tüzel kişi kullanıcılar ile üye işyerlerine tanımlanan, ek belge ve yerinde inceleme gerektiren seviye.
- **Görüntülü Görüşme:** Kullanıcının kimliğinin, Uyum Birimi tarafından yetkilendirilmiş görüşme uzmanı tarafından canlı görüntü üzerinden doğrulandığı yöntem.
- **Çipli Kimlik Okuma:** Kullanıcının çipli kimlik kartının Mavikanat Cüzdan mobil uygulaması üzerinden NFC ile okutulması ve yüz eşleştirmesi yapılması yöntemi.
- **Anlaşmalı Nokta:** Kimlik doğrulama hizmeti sunmak üzere şirketle sözleşme imzalamış hizmet noktası.
- **Yüksek Riskli Kullanıcı:** İşlemGözü tarafından risk skoru yükseltilen veya Uyum Birimi tarafından bu kapsamda değerlendirilen kullanıcı.
- **KIM-01:** Kimlik Doğrulama Başvuru Formu.
- **KIM-02:** Görüntülü Görüşme Tutanağı.
- **KIM-03:** Yüksek Risk Değerlendirme Formu.
- **KIM-04:** Seviye Düşürme Onay Formu.
- **KIM-05:** Kurumsal Doğrulama Belge Listesi.
- **Uyum Birimi:** Bu prosedürün sahibi olan ve doğrulama süreçlerinin işletilmesinden sorumlu birim.

## 3. Hesap Seviyeleri ve Açılan Hizmetler

### 3.1 Temel Seviye

Kullanıcı, Mavikanat Cüzdan kaydını tamamladığında otomatik olarak temel seviyede açılır. Bu seviyede cüzdana para yükleme, fatura ödeme, kendi hesabına ait kart bilgilerini görüntüleme ve DestekMasası üzerinden talep oluşturma hizmetleri açıktır. Para transferi, MaviKart talebi ve üye işyeri işlemleri kapalıdır.

Temel seviyede şirket içi olarak günlük en fazla 3 fatura ödeme işlemi yapılabilir; bu sayı Uyum Birimi önerisi ve Genel Müdür Yardımcısı onayıyla değiştirilebilir.

### 3.2 Doğrulanmış Seviye

Kimlik doğrulaması başarıyla tamamlanan gerçek kişi kullanıcılar bu seviyeye alınır. Bu seviyede para transferi, MaviKart başvurusu ve fiziki kart teslimi, otomatik fatura talimatı, QR ile ödeme ve MaviPOS Panel üzerinden bireysel üye işyeri başvurusu hizmetleri açılır.

### 3.3 Kurumsal Seviye

Tüzel kişiler ve üye işyerleri için açılan seviyedir. Kurumsal seviyede MaviPOS Panel tam yetkili erişim, toplu ödeme dosyası yükleme, alt kullanıcı tanımlama ve mutabakat raporu indirme hizmetleri açılır. Bu seviyeye geçiş için KIM-05 listesindeki belgelerin tamamı ile yerinde inceleme zorunludur.

### 3.4 Seviye Karşılaştırma Tablosu

| Özellik | Temel | Doğrulanmış | Kurumsal |
|---|---|---|---|
| Kimlik doğrulaması | Gerekmez | Zorunlu | Zorunlu + yerinde inceleme |
| Para transferi | Kapalı | Açık | Açık |
| MaviKart | Kapalı | Açık | Açık |
| MaviPOS Panel | Kapalı | Bireysel başvuru | Tam yetki |
| Günlük fatura ödeme adedi (iç limit) | 3 | 20 | 100 |
| İç sonuçlanma süresi | Anında | 1 iş günü | 5 iş günü |

## 4. Kimlik Doğrulama Yöntemleri

### 4.1 Görüntülü Görüşme

Kullanıcı, Mavikanat Cüzdan üzerinden randevu talep eder. Talep, en geç 2 iş günü içinde bir görüşme saatine atanır. Görüşme sırasında kimlik belgesinin ön ve arka yüzü gösterilir, kullanıcıdan KIM-01'de yer alan bilgileri sesli olarak teyit etmesi istenir ve görüşme uzmanı KIM-02 tutanağını düzenler. Görüşme kaydı, tutanakla birlikte 10 yıl saklanır.

### 4.2 Çipli Kimlik Okuma

Kullanıcı, çipli kimlik kartını mobil uygulama üzerinden okutur ve yüz eşleştirmesi adımını tamamlar. Sistem tarafından üretilen doğrulama sonucu İşlemGözü'ne otomatik olarak aktarılır. Yüz eşleştirmesinin başarısız olması hâlinde kullanıcı görüntülü görüşmeye yönlendirilir.

### 4.3 Anlaşmalı Noktada Doğrulama

Görüntülü görüşme ve çipli kimlik okuma yöntemlerinin kullanılamadığı durumlarda veya tekrar hakkı tükenen kullanıcılar için anlaşmalı noktalarda doğrulama yapılır. Nokta görevlisi kimlik belgesini görsel olarak kontrol eder, KIM-01 formunu ıslak imzalı olarak alır ve belgeyi aynı gün içinde Uyum Birimi'ne iletir.

## 5. İstenen Bilgi ve Belgeler

Gerçek kişilerden ad, soyad, doğum tarihi, uyruk, kimlik belgesi seri numarası, vergi kimlik numarası, yerleşim adresi, iletişim bilgisi ve meslek bilgisi istenir. Tüzel kişilerden ayrıca ticaret unvanı, vergi kimlik numarası, ticaret sicil numarası, yetkili imza sirküleri, faaliyet belgesi ve nihai fayda sahibi beyanı istenir. Yüksek riskli kullanıcılardan KIM-03 kapsamında gelir belgesi, faaliyet konusu açıklaması ve işlem gerekçesi beyanı talep edilebilir.

Belgelerin aslı görülmeden veya elektronik doğrulaması yapılmadan süreç başlatılmaz. Eksik belgeyle yapılan başvurular DestekMasası üzerinden kullanıcıya bildirilir ve 10 iş günü içinde tamamlanmayan başvurular kapatılır.

## 6. Doğrulama Süreci ve İç Süreler

### 6.1 Başvuru ve Ön Kontrol

Başvuru, Mavikanat Cüzdan üzerinden alınır ve aynı gün içinde Uyum Birimi ön kontrol ekibi tarafından incelenir. Ön kontrolde belge bütünlüğü ve bilgi tutarlılığı kontrol edilir; eksiklik bulunması hâlinde kullanıcıya aynı gün bildirim yapılır.

### 6.2 Sonuçlanma Süreleri

| Başvuru türü | İç sonuçlanma süresi |
|---|---|
| Çipli kimlik okuma | Anında (otomatik) |
| Görüntülü görüşme | 1 iş günü |
| Anlaşmalı noktada doğrulama | 2 iş günü |
| Kurumsal seviye | 5 iş günü |
| Yüksek riskli kullanıcı ek incelemesi | 3 iş günü |

Süreler, belgelerin tamamlanmasını takip eden iş gününden itibaren işlemeye başlar.

### 6.3 Başarısız Doğrulama ve Tekrar Hakkı

Doğrulamanın başarısız olması hâlinde kullanıcıya gerekçe kategorisi DestekMasası üzerinden bildirilir. Kullanıcının 24 saat sonra geçerli olmak üzere toplam 3 tekrar hakkı vardır. Üçüncü başarısız denemeden sonra kullanıcı 30 gün boyunca yeni doğrulama başvurusu yapamaz; bu sürenin sonunda yalnızca anlaşmalı noktada doğrulama yöntemiyle başvurabilir. Tekrar denemeler için ücret alınmaz.

## 7. Yüksek Riskli Kullanıcılar

İşlemGözü tarafından risk skoru yükseltilen kullanıcılar Uyum Birimi tarafından KIM-03 ile değerlendirilir. Bu kullanıcılardan ek gelir belgesi, işlem gerekçesi beyanı ve gerektiğinde kaynak belgesi istenir. Ek belgelerin tamamlanması için kullanıcıya 5 iş günü verilir.

Yüksek riskli kullanıcıların doğrulanmış seviyeye geçişi, Uyum Birimi yöneticisi ve Uyum Görevlisi'nin birlikte onayıyla gerçekleşir. Kurumsal seviyeye geçişte ayrıca Genel Müdür Yardımcısı onayı aranır.

## 8. Seviye Düşürme

Aşağıdaki hâllerde kullanıcının seviyesi düşürülür:

- Doğrulama bilgilerinde sonradan tespit edilen tutarsızlık,
- İşlemGözü tarafından üretilen yüksek risk uyarısı,
- Kullanıcının bilgi güncelleme talebini 15 iş günü içinde yerine getirmemesi,
- Kurumsal seviyede belge geçerliliğinin sona ermesi.

Seviye düşürme kararı KIM-04 ile kayıt altına alınır ve kullanıcıya en geç 3 iş günü içinde gerekçesiyle bildirilir. Kullanıcı, bildirim tarihinden itibaren 10 iş günü içinde DestekMasası üzerinden itiraz edebilir; itiraz Uyum Birimi tarafından 5 iş günü içinde sonuçlandırılır. Seviye düşürme sırasında kullanıcının mevcut bakiyesi korunur; yalnızca yeni hizmet başvuruları kapatılır.

## 9. Yetki ve Onay Mercileri

| İşlem | Onay mercii |
|---|---|
| Temel seviyeden doğrulanmış seviyeye geçiş | Uyum Birimi uzmanı |
| Görüntülü görüşme istisnası | Uyum Birimi yöneticisi |
| Yüksek riskli kullanıcı doğrulaması | Uyum Birimi yöneticisi + Uyum Görevlisi |
| Kurumsal seviye açılışı | Uyum Görevlisi + Genel Müdür Yardımcısı |
| Seviye düşürme | Uyum Birimi yöneticisi |
| İç limit değişikliği | Genel Müdür Yardımcısı |

## 10. Ücretler

Görüntülü görüşme, çipli kimlik okuma ve anlaşmalı noktada doğrulama hizmetleri ücretsizdir. Yeniden doğrulama talepleri için ücret alınmaz. Fiziki MaviKart teslimi için kargo bedeli olarak 75 TL alınır; bu tutar kampanya dönemlerinde Genel Müdür Yardımcısı onayıyla sıfırlanabilir.

## 11. Kayıt ve Denetim İzleri

Doğrulama sürecine ilişkin tüm formlar, görüşme kayıtları ve kararlar 10 yıl süreyle saklanır. İşlemGözü üzerindeki doğrulama kayıtları değiştirilemez biçimde tutulur; erişim yetkisi Uyum Birimi ve İç Denetim ile sınırlıdır. Uyum Birimi, süreçlerin bu prosedüre uygunluğunu yılda en az iki kez gözden geçirir ve sonuçları Uyum Görevlisi'ne raporlar.

## 12. İlgili Belgeler

- «Elektronik Para Hesabı Kullanım Koşulları»
- KIM-01 Kimlik Doğrulama Başvuru Formu
- KIM-02 Görüntülü Görüşme Tutanağı
- KIM-03 Yüksek Risk Değerlendirme Formu
- KIM-04 Seviye Düşürme Onay Formu
- KIM-05 Kurumsal Doğrulama Belge Listesi

## Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 4.1 | 01.12.2025 | Yüksek riskli kullanıcılar için ek belge ve onay mercileri düzenlendi; seviye düşürme ve itiraz süreçleri ayrı bölüm olarak eklendi. |
| 4.0 | 15.03.2025 | Anlaşmalı noktada doğrulama yöntemi ve kurumsal seviye belge listesi eklendi. |
| 3.2 | 10.09.2024 | İç sonuçlanma süreleri ve tekrar hakkı yeniden düzenlendi. |
| 3.1 | 05.02.2024 | Görüntülü görüşme randevu süreci güncellendi. |
