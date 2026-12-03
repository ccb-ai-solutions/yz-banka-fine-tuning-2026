---
doc_id: mk_itiraz_v2_0
doc_family: mk_itiraz
title: İşlem İtirazı ve Geri Ödeme Prosedürü
type: procedure
source: synthetic
company: Mavikanat Ödeme ve Elektronik Para A.Ş. (kurgusal)
version: 2.0
effective_date: 2025-09-15
owner: Müşteri Operasyonları
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# İşlem İtirazı ve Geri Ödeme Prosedürü

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Mavikanat Ödeme ve Elektronik Para A.Ş. müşterilerinin Mavikanat Cüzdan ve MaviKart üzerinden gerçekleştirdikleri işlemlere ilişkin itirazların hangi kanallardan alınacağını, hangi belgelerle kayda geçirileceğini, hangi iç sürelerde değerlendirileceğini, geçici iade uygulamasının koşullarını ve sonuçlandırma usulünü belirlemektir.

Bu prosedür; gerçek ve tüzel kişi müşterilerin kart, cüzdan ve üye işyeri işlemlerine yönelik itirazlarını kapsar. Ürün ve hizmetlere ilişkin genel nitelikteki şikâyetler, itiraz niteliği taşımayan talep ve öneriler ile üye işyerlerinin kendi aralarındaki uyuşmazlıklar bu prosedürün kapsamı dışındadır; bunlar «Müşteri Şikâyet Prosedürü» hükümlerine göre işlenir.

İtiraz süreçlerinde ilgili mevzuata, kart sistemi kurallarına ve «MaviKart Ön Ödemeli Kart Ürün Koşulları»nda yer alan hükümlere uyulur. Bu prosedürde yer alan süreler şirketin iç işleyişine ilişkin olup müşteriye karşı taahhüt edilen azami süreler değildir.

## 2. Tanımlar

- **İtiraz:** Müşterinin, hesabına veya kartına yansıyan bir işlemin tutarını, niteliğini ya da gerçekleşip gerçekleşmediğini kabul etmediğine dair bildirimidir.
- **İtiraz sahibi:** Adına işlem yapılan hesabın veya kartın sahibi gerçek ya da tüzel kişi müşteridir.
- **Ters kayıt:** İtirazın kabulü hâlinde işlemin, kart sistemi üzerinden işlem yönüne göre düzeltilmesi talebidir.
- **Geçici iade:** İtirazın nihai sonucu beklenmeksizin, müşteri lehine koşullu olarak yapılan tutar iadesidir.
- **İşlemGözü:** İşlemlerin izlendiği, itiraz kayıtlarının ilişkilendirildiği iç sistemdir.
- **DestekMasası:** Müşteri taleplerinin kayıt altına alındığı ve takip edildiği talep yönetim sistemidir.
- **MaviPOS Panel:** Üye işyerlerinin işlem ve itiraz bilgilerini görüntülediği panelidir.
- **İş günü:** Cumartesi, pazar ve resmî tatil günleri dışındaki günlerdir.

## 3. İtiraz Kanalları ve Kayıt

### 3.1 Kabul Edilen Kanallar

İtirazlar aşağıdaki kanallardan kabul edilir:

| Kanal | Kabul koşulu | Kayıt yeri |
|---|---|---|
| Mavikanat Cüzdan uygulaması | Müşterinin kendi hesabıyla giriş yapması | DestekMasası (otomatik) |
| MaviKart çağrı merkezi | Kimlik doğrulamasının tamamlanması | DestekMasası |
| Şirket internet sitesi iletişim formu | Formun eksiksiz doldurulması | DestekMasası |
| Genel Müdürlük yazılı başvuru | Islak imzalı dilekçe veya güvenli elektronik imza | DestekMasası (elle) |
| Üye işyeri itirazları | MaviPOS Panel üzerinden başvuru | MaviPOS Panel |

Sosyal medya mesajları, sözlü olarak üçüncü kişilere iletilen bildirimler ve doğrulanmamış e-posta mesajları itiraz başvurusu olarak kabul edilmez; müşteri uygun kanala yönlendirilir.

### 3.2 Kayıt ve Kimlik Doğrulama

Her itiraz, alındığı anda DestekMasası'nda talep numarası verilerek kaydedilir. Kayıt sırasında işlem tarihi, tutarı, işlem referans numarası, işlem türü ve itiraz gerekçesi zorunlu alanlardır. Kimlik doğrulaması tamamlanmayan başvurular "beklemede" statüsünde tutulur ve 3 iş günü içinde tamamlanmazsa müşteriye yazılı bildirim yapılarak talep kapatılır.

İtirazlar, kayıt anından itibaren en geç 1 iş günü içinde Müşteri Operasyonları bünyesindeki İtiraz Ekibi'ne atanır. İşlemGözü üzerinden işlem kaydı, cihaz bilgisi ve varsa üye işyeri bilgisi eşleştirilir.

## 4. İtiraz Türleri

### 4.1 Sınıflandırma

İtirazlar aşağıdaki dört ana türde sınıflandırılır. Sınıflandırma, ön inceleme sonucunda İtiraz Ekibi tarafından yapılır ve müşteriye bildirilir.

| Kod | Tür | Kapsam | İlk inceleme birimi |
|---|---|---|---|
| ITZ-01 | Yetkisiz işlem | Müşterinin bilgisi ve rızası dışında gerçekleştiği iddia edilen işlemler | İtiraz Ekibi |
| ITZ-02 | Teslim edilmeyen mal veya hizmet | Bedeli ödenen malın teslim edilmemesi veya hizmetin sunulmaması | İtiraz Ekibi |
| ITZ-03 | Mükerrer işlem | Aynı işlemin birden fazla kez tutara yansıması | İtiraz Ekibi |
| ITZ-04 | Hatalı tutar | İşlemin onaylanan tutardan farklı bir tutarla gerçekleşmesi | İtiraz Ekibi |

### 4.2 Önceliklandırma

ITZ-01 kodlu itirazlar yüksek riskli kabul edilir; kayıt anında kartın veya cüzdan hesabının işlemlere kapatılması önerilir ve bu öneri müşterinin onayına sunulur. ITZ-03 ve ITZ-04 kodlu itirazlar, belge tamlığı sağlandığında öncelikli sıraya alınır.

## 5. İstenen Belgeler

İtirazın türüne göre aşağıdaki belgeler istenir. Belgelerin tamamlanması için müşteriye tanınan süre, ilk bildirim tarihinden itibaren 10 iş günüdür; süre içinde tamamlanmayan başvurular eksik belge gerekçesiyle kapatılır ve müşteriye yazılı bildirim yapılır.

| Belge | Zorunlu olduğu tür | Form kodu |
|---|---|---|
| İşlem İtiraz Formu | Tüm türler | ITI-01 |
| Ek Belge ve Beyan Formu | ITZ-01, ITZ-02 | ITI-02 |
| Sipariş ve teslim yazışmaları | ITZ-02 | — |
| Hesap veya kart hareket dökümü | ITZ-03, ITZ-04 | — |
| Üye işyeri satış belgesi | ITZ-04 | — |
| Yetkisiz işlem beyanı | ITZ-01 | ITI-02 |

Üye işyerlerinden ITZ-02 kapsamında istenen teslim belgeleri için tanınan süre 7 iş günüdür. Bu süre içinde yanıt verilmemesi hâlinde dosya, mevcut bilgi ve belgeler üzerinden değerlendirilir.

## 6. Geçici İade Uygulaması

### 6.1 İç Koşullar

Geçici iade, aşağıdaki koşulların tamamının sağlanması hâlinde uygulanabilir:

- İtirazın ITZ-01 veya ITZ-03 kodlu olması,
- İşlemin son 90 gün içinde gerçekleşmiş olması,
- Müşterinin kimlik doğrulamasının tamamlanmış ve ITI-01 formunun alınmış olması,
- İşlemGözü incelemesinde müşteri lehine belirgin bir uyuşmazlık göstergesinin bulunması,
- Aynı işlem için daha önce geçici iade yapılmamış olması.

ITZ-02 ve ITZ-04 kodlu itirazlarda geçici iade uygulanmaz; bu dosyalar doğrudan nihai değerlendirmeye alınır.

### 6.2 Onay Yetkileri

Geçici iade kararı, tutara göre aşağıdaki yetki sınırlarına göre verilir. Onaylar ITI-03 formu ile alınır ve DestekMasası kaydına eklenir.

| Tutar aralığı | Onay yetkisi |
|---|---|
| 2.500 TL ve altı | İtiraz Ekibi görevlisi |
| 2.501 TL – 20.000 TL | Müşteri Operasyonları yöneticisi |
| 20.001 TL – 100.000 TL | Müşteri Operasyonları direktörü |
| 100.000 TL üzeri | Müşteri Operasyonları direktörü ve Risk Yönetimi müdürü (birlikte) |

Geçici iade, kararın onaylanmasından itibaren en geç 1 iş günü içinde müşterinin hesabına veya kartına yansıtılır. İtirazın nihai sonucu red yönünde ise geçici iade tutarı, müşteriye 5 iş günü önceden yazılı bildirim yapılarak geri alınır.

## 7. Kart Sistemine Başvuru ve İç Süreler

Ters kayıt başvurusu, ITI-04 formu düzenlenerek yapılır. Başvuru için iç süreler aşağıdaki gibidir:

| İtiraz türü | Kart sistemine başvuru için son iç süre |
|---|---|
| ITZ-01 | İtiraz kaydından itibaren 5 iş günü |
| ITZ-02 | İtiraz kaydından itibaren 10 iş günü |
| ITZ-03 | İtiraz kaydından itibaren 7 iş günü |
| ITZ-04 | İtiraz kaydından itibaren 7 iş günü |

Kart sistemine başvuru, İtiraz Ekibi tarafından hazırlanır ve Müşteri Operasyonları yöneticisinin onayıyla gönderilir. Başvuruya ilişkin masraflar şirket tarafından karşılanır; müşteriden itiraz ücreti alınmaz. Kart sisteminden gelen bilgi ve belgeler, alındığı tarihten itibaren 2 iş günü içinde dosyaya eklenir.

## 8. Müşteriye Ara Bilgilendirme

Müşteriye ilk bilgilendirme, itirazın kaydedilmesinden itibaren 2 iş günü içinde yapılır. Sonraki bilgilendirmeler, dosya açık kaldığı sürece en geç 10 iş günü aralıkla tekrarlanır. Bilgilendirme; itirazın mevcut durumu, tamamlanması beklenen belgeler ve öngörülen sonuçlandırma tarihini içerir.

Ara bilgilendirmeler Mavikanat Cüzdan bildirimi ve e-posta yoluyla yapılır; tüzel kişi müşterilerde ayrıca MaviPOS Panel üzerinden görünür kılınır. İletişim adresi mavikanat.example alan adlı kurumsal adresler üzerinden yürütülür.

## 9. Sonuçlandırma Süreleri

İtirazlar, aşağıdaki azami iç süreler içinde sonuçlandırılır:

| İtiraz türü | Sonuçlandırma süresi |
|---|---|
| ITZ-01 | 15 iş günü |
| ITZ-03 | 10 iş günü |
| ITZ-04 | 10 iş günü |
| ITZ-02 | 30 iş günü |

Üye işyeri yanıtının beklenmesi, kart sisteminden ek bilgi talep edilmesi gibi hâllerde süre, dosya gerekçesi yazılarak Müşteri Operasyonları yöneticisi onayıyla bir kez ve en fazla 15 iş günü uzatılabilir. Uzatma kararı müşteriye aynı gün bildirilir.

Sonuç, ITI-05 formu ile müşteriye yazılı olarak bildirilir. Kabul edilen itirazlarda tutar, karar tarihinden itibaren 2 iş günü içinde müşterinin hesabına veya kartına yansıtılır.

## 10. Reddedilen İtirazda Müşterinin Seçenekleri

İtirazı reddedilen müşteriye gönderilen ITI-05 formunda aşağıdaki seçenekler açıkça belirtilir:

- Kararın gerekçesinin yazılı olarak talep edilmesi,
- Aynı işlem için yeni bilgi ve belge sunulması kaydıyla dosyanın yeniden incelenmesinin talep edilmesi,
- «Müşteri Şikâyet Prosedürü» kapsamında şikâyet başvurusunda bulunulması,
- İlgili mevzuat kapsamındaki başvuru yollarının kullanılması.

Yeniden inceleme talebi, karar bildiriminden itibaren 30 gün içinde yapılabilir ve en geç 10 iş günü içinde sonuçlandırılır. Yeniden inceleme talepleri, ilk dosyayı değerlendiren ekip dışındaki bir görevliye atanır.

## 11. Kayıt, Raporlama ve Gözden Geçirme

Tüm itiraz kayıtları, ekleri ve kararları DestekMasası ve İşlemGözü üzerinde en az 10 yıl süreyle saklanır. Müşteri Operasyonları, her ayın ilk 5 iş günü içinde itiraz türleri, ortalama sonuçlandırma süresi, geçici iade tutarları ve ret oranlarını içeren bir raporu Risk Yönetimi ve Üst Yönetime sunar.

Bu prosedür, Müşteri Operasyonları tarafından yılda en az bir kez gözden geçirilir. İtiraz hacimlerinde veya ret oranlarında belirgin artış görülmesi hâlinde ara gözden geçirme yapılır.

## 12. Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 2.0 | 15.09.2025 | İtiraz türleri kodlandırıldı; geçici iade onay yetkileri ve iç süreler yeniden düzenlendi; ara bilgilendirme ve yeniden inceleme adımları eklendi. |
| 1.0 | 03.04.2023 | Prosedürün ilk yayımlanması. |
