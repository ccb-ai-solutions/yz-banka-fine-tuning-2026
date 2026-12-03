---
doc_id: dk_bakim_v2_6
doc_family: dk_bakim
title: Bakım ve Arıza Yönetimi Prosedürü
type: procedure
source: synthetic
company: Demirkapan Makine Sanayi A.Ş. (kurgusal)
version: 2.6
effective_date: 2025-11-01
owner: Bakım Müdürlüğü
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Bakım ve Arıza Yönetimi Prosedürü

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Demirkapan Makine Sanayi A.Ş.'nin Eskişehir ve Konya fabrikalarında bulunan üretim makineleri, yardımcı ekipman ve altyapı tesislerinin planlı bakımının yapılması, arızaların bildirilmesi, önceliklendirilmesi ve giderilmesine ilişkin yöntemleri, sorumlulukları ve kayıt düzenini belirlemektir.

Bu prosedür; üretim, kalite, lojistik ve altyapı birimlerinde kullanılan tüm makine ve ekipmanı kapsar. Bina ve arsa ile ilgili yatırım kararları, bilgi teknolojileri donanımının bakımı ve araç filosu bakımı bu prosedürün kapsamı dışındadır.

Bu prosedür, ilgili mevzuat hükümleri ile birlikte uygulanır. Yedek parçaların stoklanması ve depolanmasına ilişkin hususlarda «Stok ve Depo Yönetimi Prosedürü» esas alınır.

## 2. Tanımlar

- **Bakım Müdürlüğü:** Prosedürün sahibi olan, iki fabrikadaki bakım faaliyetlerini planlayan ve koordine eden birim.
- **Makine sınıfı:** Makinelerin üretim sürekliliğine etkisine göre A, B ve C olarak yapılan sınıflandırma.
- **Planlı bakım:** Önceden tanımlanmış periyotlarda yapılan koruyucu bakım, kontrol ve ayar faaliyetleri.
- **Arıza:** Bir makinenin veya ekipmanın tanımlı işlevini yerine getirememesi durumu.
- **Öncelik seviyesi:** Arızanın üretim, kalite ve iş güvenliği üzerindeki etkisine göre belirlenen P1–P4 sınıflandırması.
- **Müdahale süresi:** Arıza bildiriminin sistemde kayda geçtiği andan itibaren bakım ekibinin müdahaleye başlamasına kadar geçen azami süre.
- **Giderme süresi:** Müdahale başlangıcından makinenin üretime uygun hâle gelmesine kadar geçen azami süre.
- **Kritik yedek parça:** Stokta bulunmaması hâlinde P1 veya P2 seviyesinde arıza doğurma olasılığı yüksek olan, Bakım Müdürlüğü tarafından bu şekilde tanımlanmış parça.
- **Enerji kesme ve etiketleme (EK-E):** Bakım öncesinde makinenin tüm enerji kaynaklarından ayrılması, kilitlenmesi ve etiketlenmesi işlemi.
- **Ekipman etkinliği (OEE):** Kullanılabilirlik, performans ve kalite bileşenlerinden oluşan ekipman etkinlik göstergesi.
- **DKP-ERP:** Kurumsal kaynak planlama sistemi.
- **ServisTakip:** Arıza ve bakım kayıtlarının tutulduğu servis kayıt sistemi.
- **KaliteNet:** Kalite kayıtlarının ve göstergelerin izlendiği sistem.

## 3. Makine Sınıfları ve Planlı Bakım Periyotları

### 3.1 Makine Sınıfları

Makineler, üretim sürekliliğine etkisine göre aşağıdaki şekilde sınıflandırılır:

| Sınıf | Tanım | Örnek ekipman grubu |
|---|---|---|
| A | Duruşu hattı tamamen durduran, alternatifi bulunmayan makineler | CNC işleme merkezleri, pres hatları, ısıl işlem fırınları |
| B | Duruşu üretimi kısıtlayan, kısmi ikame imkânı olan makineler | Talaşlı imalat tezgâhları, taşlama ve yüzey işlem üniteleri |
| C | Duruşu üretimi doğrudan etkilemeyen yardımcı ekipman | Kompresörler, aydınlatma panoları, atölye vinçleri |

Makine sınıfları Bakım Müdürlüğü tarafından belirlenir, Fabrika Müdürünün onayıyla yürürlüğe girer ve DKP-ERP'deki ekipman kartında güncellenir. Sınıf değişikliği talepleri, gerekçesiyle birlikte Bakım Müdürlüğüne iletilir.

### 3.2 Planlı Bakım Periyotları

Planlı bakım periyotları, makinenin çalışma saati ve takvim süresi esas alınarak aşağıdaki şekilde uygulanır:

| Sınıf | Periyodik bakım | Kapsamlı bakım | Yağlama kontrolü |
|---|---|---|---|
| A | 500 çalışma saati veya 3 ay | 12 ayda bir | Haftada bir |
| B | 1.000 çalışma saati veya 6 ay | 24 ayda bir | Ayda bir |
| C | 2.000 çalışma saati veya 12 ay | 36 ayda bir | Üç ayda bir |

İki ölçütten hangisi önce dolarsa o periyot esas alınır. Planlı bakım işleri, Bakım Müdürlüğü tarafından her ayın son iş gününe kadar bir sonraki ay için planlanır ve BAK-02 Planlı Bakım İş Emri ile ServisTakip'e işlenir. Planlı bakım tarihleri, üretim planlama birimiyle mutabakat sağlanarak kesinleştirilir.

Planlı bakımın öngörülen tarihte yapılamaması hâlinde, erteleme gerekçesi ve yeni tarih Bakım Müdürünün onayına sunulur. Bir A sınıfı makinede erteleme süresi 15 günü, B sınıfında 30 günü, C sınıfında 60 günü aşamaz.

## 4. Arıza Bildirimi ve Öncelik Seviyeleri

### 4.1 Bildirim

Arızalar, makine başındaki operatör veya vardiya sorumlusu tarafından tespit edildiği anda ServisTakip üzerinden BAK-01 Arıza Bildirim Formu doldurularak bildirilir. Sistem erişiminin bulunmadığı durumlarda bildirim, bakım nöbetçisine telefonla yapılır ve en geç 1 saat içinde ServisTakip'e kaydedilir. Sözlü bildirim tek başına kayıt yerine geçmez.

Bildirimde makine kodu, arıza tanımı, tespit zamanı, üretim etkisi ve varsa güvenlik riski belirtilir.

### 4.2 Öncelik Seviyeleri

| Seviye | Tanım | Örnek durum |
|---|---|---|
| P1 | Hat tamamen durdu veya iş güvenliği riski oluştu | A sınıfı makinede ani duruş, enerji kaçağı |
| P2 | Üretim kısıtlandı, kapasite kaybı var | B sınıfı makinede tekrarlayan kalite sapması |
| P3 | Üretim devam ediyor, arıza planlı bakımla giderilebilir | Sızıntı, titreşim artışı, gösterge hatası |
| P4 | Kozmetik veya düşük etkili arıza | Etiket, boya, aydınlatma kusuru |

Öncelik seviyesi bakım nöbetçisi tarafından önerilir, Bakım Müdürü veya yetkilendirdiği bakım şefi tarafından onaylanır. P1 ve P2 seviyesindeki arızalarda seviye değişikliği yalnızca Bakım Müdürünün onayıyla yapılabilir.

## 5. Öncelik Seviyesine Göre Müdahale Süreleri

| Seviye | Müdahale süresi | Giderme süresi | Bilgilendirme |
|---|---|---|---|
| P1 | 30 dakika | 4 saat | Fabrika Müdürü derhal, Üretim Müdürü 1 saat içinde |
| P2 | 2 saat | 1 iş günü | Bakım Müdürü 2 saat içinde |
| P3 | 1 iş günü | 3 iş günü | Bakım şefi günlük raporda |
| P4 | 3 iş günü | 10 iş günü | Haftalık bakım raporunda |

Süreler, bildirimin ServisTakip'e kaydedildiği anda başlar. Giderme süresinin aşılacağının öngörülmesi hâlinde bakım şefi, gerekçe ve tahmini tamamlanma zamanını ServisTakip'e işler ve ilgili seviyenin bilgilendirme sorumlusuna bildirir. Süre aşımları aylık bakım raporunda gerekçeleriyle birlikte değerlendirilir.

P1 seviyesindeki arızalarda yedek parça ihtiyacı doğması hâlinde, parça temini için Bakım Müdürü onayıyla ivedi talep açılır; talep DKP-ERP üzerinden oluşturulur.

## 6. Kritik Yedek Parça Stoğu

Kritik yedek parçalar, A ve B sınıfı makinelerin P1/P2 seviyesinde arıza doğurabilecek bileşenleri arasından Bakım Müdürlüğü tarafından belirlenir ve yılda en az bir kez gözden geçirilir. Liste, Fabrika Müdürünün onayıyla yürürlüğe girer.

- Her kritik parça için asgari stok seviyesi en az 2 adet, azami stok seviyesi tüketim hızına göre en fazla 6 adet olarak DKP-ERP'de tanımlanır.
- Asgari seviyenin altına düşen parçalar için DKP-ERP otomatik uyarı üretir; Bakım Müdürlüğü 2 iş günü içinde ikmal talebini başlatır.
- Kritik parça listesinde yer alan bir kalemin stokta bulunmaması hâlinde, makine çalıştırılmadan önce Bakım Müdürü ve Üretim Müdürü ortak değerlendirme yapar.
- Stok sayımı, «Stok ve Depo Yönetimi Prosedürü»nde belirtilen esaslara göre yapılır; bakım kayıtları ile depo kayıtları arasındaki farklar Bakım Müdürlüğünce tutanağa bağlanır.
- 25.000 TL'yi aşan kritik parça ikmal talepleri Fabrika Müdürünün onayına sunulur.

## 7. Bakım Sırasında Enerji Kesme ve Etiketleme

Her türlü bakım ve onarım faaliyeti, enerji kesme ve etiketleme adımları tamamlanmadan başlatılamaz. Uygulama adımları şunlardır:

1. Makine, üretimden çekilir ve operatör tarafından durdurulur.
2. Elektrik, basınçlı hava, hidrolik, gaz ve buhar kaynakları kapatılır.
3. Enerji kaynağı, bakım personelinin kendi kilidiyle kilitlenir; her personel yalnızca kendi kilidini açar.
4. BAK-04 Enerji Kesme ve Etiketleme Formu doldurulur; etiket üzerinde personel adı, tarih, saat ve iletişim bilgisi yer alır.
5. Enerjinin kesildiği, ölçüm ve boşaltma yapılarak doğrulanır.
6. Bakım tamamlandığında alan temizlenir, koruyucular yerine takılır, kilitler kaldırılır ve form bakım şefi tarafından kapatılır.

Etiketli bir makinenin kilidi, etiketi düzenleyen personel dışında hiçbir çalışan tarafından açılamaz. Zorunlu hâllerde kilit kaldırma işlemi, Bakım Müdürünün yazılı onayı ve tutanakla yapılır. Form, bakım kaydıyla birlikte saklanır.

## 8. Bakım Kayıtları

- Tüm bakım ve arıza faaliyetleri ServisTakip'e kaydedilir; kayıtlar BAK-03 Bakım Kayıt Formu ile desteklenir.
- Kayıtlarda makine kodu, tarih ve saat, yapılan işlem, kullanılan yedek parça ve sarf malzemesi, harcanan süre ve işi yapan personel yer alır.
- Kayıtlar, işin tamamlanmasından itibaren en geç 1 iş günü içinde sisteme girilir.
- Kaliteyi etkileyen bakım faaliyetleri KaliteNet'e işlenir.
- Bakım kayıtları, ilgili mevzuat ve şirket saklama esasları doğrultusunda en az 5 yıl saklanır.
- Kayıtların eksiksizliği, Bakım Müdürlüğü tarafından ayda bir kontrol edilir; eksiklik tespit edilen kayıtlar 5 iş günü içinde tamamlanır.

## 9. Ekipman Etkinliğinin İzlenmesi

A ve B sınıfı makineler için ekipman etkinliği (OEE) aylık olarak hesaplanır ve KaliteNet'e kaydedilir. Hesaplama; kullanılabilirlik, performans ve kalite bileşenlerinin çarpımıyla yapılır.

- Şirket hedefi, A sınıfı makinelerde aylık OEE değerinin %85, B sınıfı makinelerde %80 olmasıdır.
- Hedefin 5 puan altına düşen makineler için Bakım Müdürlüğü, ilgili üretim birimiyle birlikte kök neden çalışması başlatır ve sonucu 15 iş günü içinde BAK-06 Ekipman Etkinliği Değerlendirme Raporu ile Fabrika Müdürüne sunar.
- OEE sonuçları, planlı bakım periyotlarının gözden geçirilmesinde girdi olarak kullanılır.
- Göstergeler her ayın ilk 5 iş günü içinde bir önceki aya ait olacak şekilde yayımlanır.

## 10. Sorumluluklar

| Birim / Rol | Sorumluluk |
|---|---|
| Bakım Müdürlüğü | Prosedürün sahipliği, planlama, kritik parça listesi, raporlama |
| Bakım şefi | İş emri açma, EK-E uygulamasının denetimi, kayıt kontrolü |
| Bakım personeli | Müdahale, kayıt girişi, kilit ve etiket uygulaması |
| Üretim birimi | Arıza bildirimi, makinenin bakıma hazırlanması |
| Fabrika Müdürü | Makine sınıfı, kritik parça listesi ve limit üstü taleplerin onayı |

## 11. Yürürlük ve Revizyon

Bu prosedür 01.11.2025 tarihinde yürürlüğe girer ve yürürlükten önceki sürümü kaldırır. Prosedür, Bakım Müdürlüğü tarafından yılda en az bir kez gözden geçirilir; esaslı değişiklikler Fabrika Müdürünün onayıyla yürürlüğe konur. Görüş ve öneriler bakim.prosedur@demirkapan.example adresine iletilir.

## Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 2.6 | 01.11.2025 | Öncelik seviyelerine göre müdahale ve giderme süreleri tablolaştırıldı; enerji kesme ve etiketleme adımları ayrı bölüm olarak düzenlendi; kritik yedek parça onay limiti eklendi. |
| 2.5 | 15.03.2024 | Makine sınıfları ve planlı bakım periyotları güncellendi; OEE hedefleri tanımlandı. |
| 2.4 | 10.06.2022 | Arıza bildirim formu ve kayıt saklama esasları revize edildi. |
