---
doc_id: mk_uye_isyeri_v3_0
doc_family: mk_uye_isyeri
title: Üye İşyeri Başvuru ve Risk Değerlendirme Esasları
type: guideline
source: synthetic
company: Mavikanat Ödeme ve Elektronik Para A.Ş. (kurgusal)
version: 3.0
effective_date: 2025-05-01
owner: Üye İşyeri Yönetimi
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Üye İşyeri Başvuru ve Risk Değerlendirme Esasları

## 1. Amaç ve Kapsam

Bu yönerge, Mavikanat Ödeme ve Elektronik Para A.Ş. bünyesinde üye işyeri kabul sürecinin yürütülmesine, başvuru belgelerinin toplanmasına, sektör bazlı kabul politikasının uygulanmasına, risk puanlamasına, yerinde ziyaret koşullarına, blokaj ve teminat uygulamasına, hakediş ödeme günü seçeneklerine ve işlem izleme kurallarına ilişkin esasları belirler.

Bu yönerge; MaviPOS Panel üzerinden yürütülen tüm üye işyeri başvurularını, mevcut üye işyerlerinin yeniden değerlendirilmesini ve sözleşme kapsamındaki işlem izleme faaliyetlerini kapsar. Üye işyeri komisyon oranları ile kart sistemi kuralları bu yönergenin kapsamı dışındadır.

Bu yönerge, ilgili mevzuat ve şirket içi düzenlemelerle birlikte uygulanır. Harcama itirazlarına ilişkin süreçler «İşlem İtirazı ve Geri Ödeme Prosedürü» kapsamında yürütülür.

## 2. Tanımlar

- **Üye işyeri:** MaviPOS Panel üzerinden sözleşme akdedilerek ödeme kabul etmesine izin verilen gerçek veya tüzel kişiyi ifade eder.
- **Başvuru dosyası:** Başvuru sahibinin UI-01 Başvuru Formu ile birlikte sunduğu belgelerin ve değerlendirme kayıtlarının bütününü ifade eder.
- **Risk puanı:** Başvuru sahibinin sektör, faaliyet geçmişi, mali yapı ve işlem profili unsurları üzerinden hesaplanan, 0 ile 100 arasındaki puanı ifade eder.
- **Yerinde ziyaret:** Başvuru sahibinin beyan ettiği faaliyet adresinde, Üye İşyeri Yönetimi tarafından görevlendirilen personelce yapılan fiziki doğrulama faaliyetini ifade eder.
- **Blokaj:** Üye işyerine ait hakedişlerin, risk değerlendirmesi veya işlem izleme bulgusu sonucunda kısmen ya da tamamen ödenmesinin geçici olarak durdurulmasını ifade eder.
- **Teminat:** Üye işyerinin risk seviyesine göre şirket lehine tesis etmesi gereken nakit bloke, banka teminat mektubu veya şirket içi kabul edilen diğer güvenceyi ifade eder.
- **Hakediş ödeme günü:** Üye işyerine ait işlem tutarlarının, işlem gününden itibaren kaç iş günü sonra ödeneceğini gösteren seçeneği ifade eder.
- **İşlemGözü:** İşlem izleme ve kural motoru hizmetini ifade eder.
- **DestekMasası:** Üye işyeri ve kullanıcı taleplerinin kayıt altına alındığı talep yönetim sistemini ifade eder.

## 3. Başvuru Süreci ve Belgeler

### 3.1 Genel akış

Başvurular yalnızca MaviPOS Panel üzerinden alınır. Panel dışından (e-posta, kargo, elden) iletilen başvurular, kayıt altına alınmak üzere DestekMasası'nda talep açılarak panele yönlendirilir. Süreç aşağıdaki adımlardan oluşur:

| Adım | Sorumlu | Süre |
|---|---|---|
| Ön inceleme ve belge tamlık kontrolü | Üye İşyeri Yönetimi – Başvuru Ekibi | 2 iş günü |
| Risk puanlaması | Üye İşyeri Yönetimi – Risk Ekibi | 3 iş günü |
| Yerinde ziyaret (gerekiyorsa) | Üye İşyeri Yönetimi – Saha Ekibi | 10 iş günü içinde |
| Karar ve onay | Yetki matrisine göre (bkz. 5.2) | 2 iş günü |
| Sözleşme ve panel tanımlama | Üye İşyeri Yönetimi | 3 iş günü |

Belge tamlık kontrolünde eksiklik tespit edilirse başvuru sahibine panel üzerinden bildirim yapılır; 15 iş günü içinde tamamlanmayan başvurular "eksik belge nedeniyle kapatıldı" statüsüyle sonlandırılır.

### 3.2 Şahıs kişi işyerlerinden istenen belgeler

- UI-01 Başvuru Formu (ıslak imzalı veya elektronik imzalı)
- Vergi levhası (son 3 ay içinde alınmış)
- Nüfus cüzdanı fotokopisi veya kimlik paylaşım sistemi çıktısı
- Faaliyet konusunu gösteren belge (faaliyet belgesi, esnaf sicil kaydı veya meslek odası kaydı)
- Vergi borcu bulunmadığına dair yazılı beyan (UI-05 Beyan Formu)
- Banka hesap bilgileri ve hesabın başvuru sahibine ait olduğunu gösteren belge
- Faaliyet adresine ilişkin kira kontratı veya tapu fotokopisi
- Son 6 aya ait banka hesap hareketleri (yalnızca yüksek riskli sektörlerde)

### 3.3 Tüzel kişi işyerlerinden istenen belgeler

- UI-01 Başvuru Formu
- Ticaret sicil gazetesi (kuruluş ve son değişiklik kayıtları)
- Faaliyet belgesi
- Vergi levhası
- İmza sirküleri
- Ortaklık yapısını gösteren belge; ortakların her biri için kimlik bilgisi ve UI-06 Nihai Faydalanıcı Beyanı
- Yönetim kurulu kararı veya yetki belgesi (başvuruyu imzalayacak kişi için)
- Son 2 yıla ait bilanço ve gelir tablosu (yeni kurulan şirketlerde kuruluş bilançosu)
- Vergi borcu bulunmadığına dair yazılı beyan (UI-05)
- Faaliyet adresine ilişkin kira kontratı veya tapu fotokopisi
- Banka hesap bilgileri ve hesap sahipliği belgesi

### 3.4 Belge teslimi ve saklama

Belgeler MaviPOS Panel üzerinden dijital olarak yüklenir; aslı görülmesi gereken belgeler için saha ekibi tarafından yerinde ziyaret sırasında kontrol yapılır. Başvuru dosyası, başvurunun sonuçlanmasından itibaren 10 yıl süreyle elektronik ortamda saklanır. Reddedilen başvurulara ait dosyalar da aynı süreyle saklanır.

## 4. Sektör Kabul Politikası

### 4.1 Kabul edilmeyen sektörler

Aşağıdaki faaliyet alanlarında başvurular, belge tamlığına bakılmaksızın kabul edilmez:

- Yasa dışı bahis ve şans oyunu aracılığı
- Kripto varlık alım satım aracılığı (şirketin aracılık etmediği alanlar)
- Yetkisiz finansal aracılık ve borç verme faaliyeti
- Silah, mühimmat ve patlayıcı madde ticareti
- Tütün ve alkol ürünlerinin internet üzerinden perakende satışı
- Yetişkin içerikli yayın ve ürün satışı
- Sahte belge veya diploma temini
- Doğrudan satış piramidi yapıları ve benzeri getiri vaadi modelleri
- Fiziki adresi ve faaliyet konusu doğrulanamayan işyerleri

Kabul edilmeyen sektör listesi, Üye İşyeri Yönetimi tarafından yılda en az bir kez gözden geçirilir ve Uyum Birimi'nin görüşü alınarak güncellenir.

### 4.2 Yüksek riskli sektörler

Aşağıdaki sektörlerde faaliyet gösteren başvurular, ek belge ve yerinde ziyaret zorunluluğu ile değerlendirilir:

- Elektronik eşya ve ikinci el ürün ticareti
- Mücevher, kuyumculuk ve değerli maden ticareti
- Seyahat acenteliği ve konaklama
- Araç kiralama ve ikinci el araç ticareti
- Eğitim ve kurs hizmetleri
- Sağlık ve estetik hizmetleri
- Dijital içerik ve abonelik satışı
- Yurt dışına hizmet sunan danışmanlık faaliyetleri
- Ön ödemeli kart ve cüzdan benzeri ürünlerin bayilik satışı

Yüksek riskli sektörlerde faaliyet gösteren üye işyerleri, ilk 6 ay boyunca üç ayda bir yeniden değerlendirmeye tabi tutulur.

## 5. Risk Puanlaması

### 5.1 Puanlama bileşenleri

Risk puanı 0–100 aralığında hesaplanır ve aşağıdaki bileşenlerden oluşur:

| Bileşen | Ağırlık |
|---|---|
| Sektör risk sınıfı | %30 |
| Faaliyet süresi ve ticari geçmiş | %15 |
| Mali yapı ve ciro büyüklüğü | %20 |
| İşlem profili (tahmini işlem adedi ve tutar dağılımı) | %20 |
| Adres ve faaliyet doğrulaması | %10 |
| Başvuru sahibinin geçmiş sözleşme ilişkileri | %5 |

Puanlama MaviPOS Panel içindeki risk değerlendirme modülünde otomatik hesaplanır; hesaplamaya ilişkin girdiler Risk Ekibi tarafından doğrulanır ve dosyaya kaydedilir.

### 5.2 Karar eşikleri ve onay yetkisi

| Risk puanı | Risk sınıfı | Onay yetkisi | Ek koşul |
|---|---|---|---|
| 0–39 | Düşük | Üye İşyeri Yönetimi – Birim Yöneticisi | Yok |
| 40–69 | Orta | Üye İşyeri Yönetimi Direktörü | Yerinde ziyaret zorunlu |
| 70–100 | Yüksek | Risk Komitesi | Yerinde ziyaret ve teminat zorunlu |

Yüksek risk sınıfındaki başvurular Risk Komitesi'nde en geç 10 iş günü içinde görüşülür. Komite kararı gerekçeli olarak dosyaya işlenir.

## 6. Yerinde Ziyaret Koşulları

Yerinde ziyaret aşağıdaki hallerde zorunludur:

- Risk puanının 40 ve üzerinde olması
- Başvuru sahibinin yüksek riskli sektör listesinde yer alması
- Beyan edilen adreste başka bir işletmenin faaliyet gösterdiğine dair bulgu bulunması
- İşlem profili ile beyan edilen ciro arasında belirgin uyumsuzluk olması
- Aynı adreste son 12 ay içinde reddedilmiş veya feshedilmiş bir başvurunun bulunması

Ziyaret, başvuru sahibine en az 1 iş günü önceden bildirilir ve iki şirket personeli tarafından gerçekleştirilir. Ziyarette UI-09 Yerinde Ziyaret Formu doldurulur; adres, tabela, faaliyet konusu, personel varlığı ve POS kullanım alanı fotoğraflanarak dosyaya eklenir. Ziyaret raporu, ziyaret tarihinden itibaren 2 iş günü içinde sisteme yüklenir.

## 7. Blokaj ve Teminat Uygulaması

Yüksek risk sınıfındaki üye işyerlerinden, tahmini aylık hakediş tutarının %15'i oranında, asgari 100.000 TL teminat alınır. Orta risk sınıfındaki üye işyerleri için teminat, Risk Ekibi'nin gerekçeli önerisi ve Üye İşyeri Yönetimi Direktörü'nün onayıyla istenebilir.

Blokaj uygulaması aşağıdaki hallerde devreye alınır:

- İşlemGözü kurallarınca olağan dışı işlem yoğunluğu tespit edilmesi
- Aynı kullanıcı grubundan kısa sürede tekrarlanan ve iade oranı yüksek işlemler görülmesi
- Harcama itirazı oranının son 30 günde %1'i aşması
- Üye işyerinin faaliyetini fiilen durdurduğuna dair bildirim alınması
- Yerinde ziyaret veya belge doğrulamasında uyumsuzluk tespit edilmesi

Blokaj, hakedişin tamamına veya bir kısmına uygulanabilir; uygulama süresi ilk aşamada 7 iş günüdür. Gerekli görülürse Risk Komitesi kararıyla 30 iş gününe kadar uzatılır. Blokaj kararı ve gerekçesi üye işyerine yazılı olarak bildirilir; inceleme sonucunda blokaj kaldırılır veya teminat çağrısı yapılır. Blokaj süresince üye işyeri yeni işlem kabul edebilir; ancak hakediş ödemesi durdurulur.

## 8. Hakediş Ödeme Günü Seçenekleri

Üye işyeri, sözleşme imzası sırasında aşağıdaki hakediş ödeme günü seçeneklerinden birini seçer:

| Seçenek | Ödeme zamanı | Uygulanabilirlik |
|---|---|---|
| H1 | İşlem gününden itibaren 1 iş günü | Düşük risk sınıfı |
| H3 | İşlem gününden itibaren 3 iş günü | Tüm risk sınıfları |
| H7 | İşlem gününden itibaren 7 iş günü | Tüm risk sınıfları |

Seçenek değişikliği, üye işyerinin panel üzerinden yapacağı talep üzerine Üye İşyeri Yönetimi Birim Yöneticisi onayıyla yürürlüğe girer ve bir sonraki hakediş döneminden itibaren uygulanır. Yüksek risk sınıfındaki üye işyerleri yalnızca H7 seçeneğini kullanabilir. Ödeme günü, resmî tatil günlerine denk gelmesi halinde takip eden ilk iş gününe kayar.

## 9. İşlem İzleme Kuralları

İşlem izleme faaliyetleri İşlemGözü üzerinden yürütülür. Üye işyeri bazında aşağıdaki kurallar tanımlıdır:

- Tek işlem tutarı, üye işyerinin beyan ettiği ortalama işlem tutarının 5 katını aşması
- Saatlik işlem adedinin, son 30 günlük saatlik ortalamanın 4 katını aşması
- Aynı karta 24 saat içinde 3'ten fazla iade işlemi yapılması
- Gece 00.00–06.00 aralığında gerçekleşen işlemlerin günlük toplam içindeki payının %40'ı aşması
- Farklı kartlardan aynı IP adresine bağlı işlemlerin yoğunlaşması
- Harcama itirazı oranının aylık %1'i aşması

Kural tetiklenmeleri Risk Ekibi tarafından günlük olarak incelenir. İnceleme sonucunda üye işyerinden bilgi talebi, işlem limiti kısıtlaması, blokaj veya sözleşme feshi değerlendirmesi yapılabilir. Yüksek risk sınıfındaki üye işyerlerinin işlemleri aylık olarak raporlanır ve Risk Komitesi'ne sunulur.

## 10. Sözleşmenin Feshi Gerekçeleri

Aşağıdaki hallerde üye işyeri sözleşmesi, Üye İşyeri Yönetimi Direktörü'nün önerisi ve Risk Komitesi kararıyla derhal feshedilebilir:

- Kabul edilmeyen sektör listesindeki bir faaliyeti fiilen yürüttüğünün tespit edilmesi
- Başvuru sırasında sunulan belgelerin gerçeğe aykırı olduğunun anlaşılması
- İşlemlerin üye işyerinin kendi faaliyeti dışında bir amaçla gerçekleştirilmesi
- Harcama itirazı oranının üst üste 2 ay boyunca %2'yi aşması
- Teminat çağrısına rağmen teminatın 10 iş günü içinde tamamlanmaması
- Yerinde ziyaretin iki kez üst üste gerçekleştirilememesi
- İlgili mevzuat kapsamında yürütülen incelemelerde iş birliği yapılmaması

Fesih kararı üye işyerine yazılı olarak bildirilir; fesih tarihinde blokaj uygulanır ve hakedişler, harcama itirazı süreçlerinin sonuçlanmasının ardından kapatılır. Fesih sonrası işlem itirazları «İşlem İtirazı ve Geri Ödeme Prosedürü» kapsamında yürütülür.

## 11. Kayıt, Raporlama ve Gözden Geçirme

Üye İşyeri Yönetimi, başvuru ve risk değerlendirme süreçlerine ilişkin kayıtları MaviPOS Panel üzerinde tutar. Risk Ekibi, her ayın ilk 5 iş günü içinde önceki aya ait başvuru, ret, blokaj ve fesih istatistiklerini Risk Komitesi'ne raporlar. Bu yönerge yılda en az bir kez gözden geçirilir; mevzuat değişiklikleri veya iç sistem güncellemeleri halinde ara revizyon yapılabilir.

## 12. Yürürlük

Bu yönerge 01.05.2025 tarihinde yürürlüğe girer ve önceki sürümü yürürlükten kaldırır. Yönergede yer almayan hususlarda ilgili mevzuat ve şirketin diğer iç düzenlemeleri uygulanır.

## Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 1.0 | 15.03.2022 | Yönergenin ilk yayımlanması |
| 2.0 | 10.07.2023 | Sektör listelerinin güncellenmesi, yerinde ziyaret koşullarının eklenmesi |
| 2.1 | 22.01.2024 | Hakediş ödeme günü seçeneklerinin tanımlanması |
| 3.0 | 01.05.2025 | Risk puanlama bileşenlerinin ve onay yetkilerinin yeniden düzenlenmesi, blokaj ve teminat uygulamasının yazılı hale getirilmesi, işlem izleme kurallarının İşlemGözü ile uyumlu biçimde tanımlanması |
