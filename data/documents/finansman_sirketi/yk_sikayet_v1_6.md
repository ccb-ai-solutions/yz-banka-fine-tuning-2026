---
doc_id: yk_sikayet_v1_6
doc_family: yk_sikayet
title: Müşteri Şikâyet Prosedürü
type: procedure
source: synthetic
company: Yurtkale Finansman A.Ş. (kurgusal)
version: 1.6
effective_date: 2025-06-01
owner: Müşteri Deneyimi
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Müşteri Şikâyet Prosedürü

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Yurtkale Finansman A.Ş. müşterilerinin ve müşteri adaylarının ilettiği şikâyetlerin tek bir kanal üzerinden kayıt altına alınmasını, sınıflandırılmasını, belirlenen iç süreler içinde sonuçlandırılmasını ve kayıtların denetlenebilir biçimde saklanmasını düzenlemektir.

Bu prosedür; genel müdürlük birimleri, bölge yönetimleri, çağrı merkezi ve anlaşmalı bayileri kapsar. Taşıt finansmanı, dayanıklı tüketim malı finansmanı ve bu ürünlere bağlı tüm hizmet süreçlerinde alınan bildirimler bu prosedüre tabidir.

Şikâyetlerin yasal çerçevesi ilgili mevzuat ile belirlenmiştir; bu prosedür yalnızca şirket içi işleyişe ilişkin hükümler içerir. Bayilerin şikâyet süreçlerindeki yükümlülükleri bakımından «Bayi Çalışma Esasları» ile birlikte uygulanır.

## 2. Tanımlar

- **Şikâyet:** Müşterinin veya müşteri adayının bir ürün, hizmet, işlem, çalışan veya bayi davranışına ilişkin memnuniyetsizliğini bildirdiği başvurudur.
- **Öneri:** Şikâyet niteliği taşımayan, hizmetin geliştirilmesine yönelik bildirimdir.
- **Bilgi talebi:** Mevcut sözleşme, hesap veya başvuruya ilişkin açıklama isteğidir.
- **Takip numarası:** Her şikâyet kaydına üretilen, ŞK-YY-###### biçimindeki tekil referans numarasıdır.
- **YurtBaşvuru:** Başvuru ve şikâyet kayıtlarının tutulduğu iç sistemdir.
- **BayiNet:** Anlaşmalı bayilerin kullandığı portal ve bayi kayıt sistemidir.
- **TahsilatPlus:** Tahsilat ve ödeme işlemlerinin yürütüldüğü sistemdir.
- **Yurtkale Mobil:** Müşterilerin kullandığı mobil uygulamadır.
- **Bayi kodu:** BayiNet üzerinde tanımlı, her anlaşmalı bayiye özgü tanımlayıcıdır.
- **Konu kodu:** Şikâyetin ait olduğu on standart kategoriden birini gösteren koddur (K01–K10).
- **Önem derecesi:** Şikâyetin mali ve hukuki etkisine göre atanan S1–S4 düzeyidir.
- **İlk temas:** Şikâyetin alındığının müşteriye bildirildiği ve sorumlu uzmanın atandığı aşamadır.
- **Kapanış:** Şikâyetin sonuçlandırılarak müşteriye yazılı veya sözlü geri bildirim verildiği ve kaydın kapatıldığı durumdur.
- **Eskalasyon:** Şikâyetin çözüm yetkisinin bir üst yönetim seviyesine aktarılmasıdır.

## 3. Şikâyet Kanalları

### 3.1 Kabul Edilen Kanallar

Şikâyetler aşağıdaki kanallardan kabul edilir ve tamamı aynı kayıt havuzuna aktarılır:

| Kanal | Erişim | Kabul koşulu |
|---|---|---|
| Çağrı merkezi | 0850 200 00 00, hafta içi 09.00–18.00 | Görüşme kaydı zorunlu |
| Web formu | yurtkalefinans.example adresindeki SIK-01 Şikâyet ve Öneri Formu | Form gönderim numarası üretilir |
| Mobil uygulama | Yurtkale Mobil > Destek > Şikâyet | Oturum açmış müşteri |
| E-posta | sikayet@yurtkalefinans.example | Konu satırında sözleşme numarası |
| Bayi kanalı | BayiNet > Şikâyet Bildirimi | Bayi kodu zorunlu |
| Yazılı posta | Genel müdürlük adresi, Müşteri Deneyimi birimi | Islak imza veya e-imza |
| Yüz yüze | Genel müdürlük ve bölge ofisleri | SIK-01 formu doldurulur |

### 3.2 Kanal Dışı Bildirimler

Sosyal medya, basın ve düzenleyici kurum kanalları üzerinden gelen bildirimler Müşteri Deneyimi tarafından tespit edilerek en geç 1 iş günü içinde YurtBaşvuru'ya kaydedilir. Bu bildirimlerde kaynak bilgisi "Diğer" olarak işaretlenir.

### 3.3 Anonim Bildirimler

Kimlik bilgisi paylaşılmayan bildirimler kayda alınır; ancak bu kayıtlara takip numarası üretilmez ve müşteriye geri bildirim yapılmaz. Bu bildirimler yalnızca istatistik raporlamasında kullanılır.

## 4. Kayıt ve Takip Numarası

### 4.1 Kayıt Süresi

Her şikâyet, alındığı kanaldan bağımsız olarak en geç 1 iş günü içinde YurtBaşvuru > Şikâyet Yönetimi modülüne kaydedilir. Çağrı merkezi görüşmeleri görüşme kapanışından itibaren en geç 2 saat içinde sisteme işlenir.

### 4.2 Zorunlu Kayıt Alanları

Kayıt sırasında aşağıdaki alanların doldurulması zorunludur: kanal, bildirim tarihi ve saati, müşteri numarası, ürün türü, sözleşme numarası, bayi kodu (varsa), konu kodu, önem derecesi, atanan birim, atanan uzman ve talep özeti.

### 4.3 Takip Numarası Üretimi

Takip numarası sistem tarafından otomatik üretilir ve ŞK-YY-###### biçimindedir. Numara, kayıt tamamlandığı anda müşteriye kısa mesaj ve e-posta ile bildirilir; bildirim en geç 1 iş günü içinde yapılır. Takip numarası sonradan değiştirilmez; ilişkili kayıtlar ayrı numara alır ve ana kayda bağlanır.

### 4.4 Mükerrer Kayıt Kontrolü

Aynı müşteri numarası ve aynı konu kodu ile son 30 gün içinde açılmış bir kayıt bulunması hâlinde yeni bildirim mükerrer olarak işaretlenir ve mevcut kayda bağlanır. Mükerrer kayıtlar ayrı süre işletmez; müşteriye ilişkilendirme bilgisi verilir.

### 4.5 Konu Kodları

K01 sözleşme ve evrak, K02 taksit ve ödeme, K03 erken kapama, K04 ücret ve masraf, K05 bayi davranışı, K06 başvuru süreci, K07 iletişim ve bilgilendirme, K08 sistem ve uygulama, K09 kapatma ve teminat iadesi, K10 diğer.

## 5. İç Yanıt Süreleri

### 5.1 Önem Derecesi ve Süreler

| Önem | Tanım | İlk temas | Ara bilgilendirme | Hedef kapanış |
|---|---|---|---|---|
| S1 | Mali kayıp, hukuki risk veya 25.000 TL üzeri uyuşmazlık iddiası | 4 saat | Her 1 iş günü | 2 iş günü |
| S2 | Tekrarlanan işlem hatası, tahsilat uyuşmazlığı | 1 iş günü | Her 2 iş günü | 5 iş günü |
| S3 | Standart hizmet ve süreç şikâyeti | 1 iş günü | Her 5 iş günü | 10 iş günü |
| S4 | Bilgi talebi ve öneri | 2 iş günü | Gerekli değil | 10 iş günü |

Tüm şikâyetler için azami kapanış süresi, kayıt tarihinden itibaren 20 iş günüdür. Bu süre aşıldığında kayıt otomatik olarak eskalasyona düşer.

### 5.2 Sürenin Durması

Müşteriden ek bilgi veya belge istenmesi hâlinde kayıt "bilgi bekleniyor" statüsüne alınır ve süre durur. Müşteriye 10 iş günü içinde dönüş yapılmaması hâlinde kayıt, verilen bilgiler çerçevesinde sonuçlandırılarak kapatılır.

### 5.3 Kapanış Bildirimi

Kapanıştan önce müşteriye sonuç yazılı olarak bildirilir. S1 ve S2 kayıtlarında bildirim, Müşteri Deneyimi Müdürü onayı alındıktan sonra gönderilir.

## 6. Eskalasyon

### 6.1 Seviyeler

| Seviye | Tetikleyici | Değerlendiren | Karar süresi |
|---|---|---|---|
| 1 | Hedef kapanış süresinin aşılması | Müşteri Deneyimi Takım Lideri | 1 iş günü |
| 2 | 10 iş günü aşımı veya S1 kaydı | Müşteri Deneyimi Müdürü | 2 iş günü |
| 3 | 15 iş günü aşımı veya tekrar eden S1 | İlgili Genel Müdür Yardımcısı | 3 iş günü |
| 4 | 20 iş günü aşımı | Genel Müdür | 5 iş günü |

### 6.2 İç Yetki Limitleri

Müşteri Deneyimi Müdürü, şikâyetin sonuçlandırılması amacıyla 10.000 TL'ye kadar; ilgili Genel Müdür Yardımcısı 50.000 TL'ye kadar iyileştirme ve mahsuplaşma kararı verebilir. Bu tutarın üzerindeki kararlar Genel Müdür onayına sunulur. TahsilatPlus üzerinden yapılacak düzeltme işlemleri, karar onayı alındıktan sonra Finansal Operasyon birimi tarafından gerçekleştirilir.

### 6.3 Otomatik Eskalasyon

Eskalasyon kaydı YurtBaşvuru tarafından otomatik oluşturulur ve ilgili yöneticiye e-posta ile bildirilir. Eskalasyon gerekçesi, alınan karar ve kapanış tarihi kayda işlenir.

### 6.4 Kök Neden Analizi

Aynı konu kodunda 30 gün içinde 5 veya daha fazla şikâyet alınması hâlinde Müşteri Deneyimi, ilgili birimle birlikte kök neden analizi başlatır ve sonucu 15 iş günü içinde Müşteri Deneyimi Müdürüne raporlar.

## 7. Bayi Kaynaklı Şikâyetlerin Yönetimi

### 7.1 Kayıt

Bayi kanalıyla veya bayiye ilişkin gelen tüm şikâyetlerde bayi kodu zorunlu alandır. Bayi kodu girilmeden kayıt kapatılamaz. Bayi kaynaklı şikâyetler ayrıca "Bayi Kaynaklı" işaretiyle raporlanır.

### 7.2 Bayiden Bilgi İsteme

Müşteri Deneyimi, bayi kaynaklı şikâyetlerde BayiNet üzerinden SIK-02 Bayi Görüş Bildirim Formu ile bilgi talep eder. Bayi, talebe en geç 2 iş günü içinde yanıt verir. Yanıt verilmemesi hâlinde Müşteri Deneyimi süreci doğrudan müşteriyle yürütür ve durum bayiye yazılı olarak bildirilir.

### 7.3 Bayi Performansı

Haklı bulunan her bayi kaynaklı şikâyet, bayinin aylık performans puanından 2 puan düşürür. Bir takvim ayında 3 veya daha fazla haklı şikâyet alan bayiler için bölge yöneticisi tarafından yerinde ziyaret gerçekleştirilir ve iyileştirme planı istenir.

### 7.4 Yaptırım Süreci

Bayi kaynaklı şikâyetlerde tespit edilen ihlaller, «Bayi Çalışma Esasları» nda tanımlanan yaptırım sürecine iletilir. İletim, kaydın kapanışından itibaren 5 iş günü içinde yapılır ve bayiye geri bildirim verilir.

### 7.5 Bayi Eğitimi

Haklı bulunan şikâyetlerde tespit edilen süreç hataları, üç ayda bir düzenlenen bayi bilgilendirme toplantılarında konu başlığı olarak ele alınır.

## 8. Kayıtların Saklanması

### 8.1 Saklama Süreleri

| Kayıt türü | Ortam | Saklama süresi |
|---|---|---|
| Şikâyet dosyası ve kapanış yazışmaları | YurtBaşvuru | Kapanıştan itibaren 10 yıl |
| Çağrı merkezi ses kayıtları | Çağrı kayıt sistemi | 3 yıl |
| Bayi yazışmaları ve SIK-02 formları | BayiNet | Kapanıştan itibaren 10 yıl |
| Islak imzalı formlar ve posta evrakı | Müşteri Deneyimi arşivi | Kapanıştan itibaren 10 yıl |
| Aylık yönetim raporları | YurtBaşvuru raporlama | 5 yıl |

Saklama süreleri ilgili mevzuat ve şirket kayıt düzenlemeleri çerçevesinde uygulanır; süresi dolan kayıtlar Müşteri Deneyimi Müdürü onayıyla imha edilir ve imha tutanağı arşivde tutulur.

### 8.2 Erişim Yetkileri

Şikâyet kayıtlarına erişim; Müşteri Deneyimi çalışanları, ilgili birim yöneticileri ve iç denetim birimi ile sınırlıdır. Erişim yetkileri YurtBaşvuru rol tanımları üzerinden verilir ve yılda bir kez gözden geçirilir.

### 8.3 Raporlama

Müşteri Deneyimi, her ayın ilk 5 iş günü içinde önceki aya ait şikâyet hacmi, kanal dağılımı, ortalama kapanış süresi, eskalasyon sayısı ve bayi kaynaklı şikâyet oranını içeren raporu Genel Müdürlüğe sunar. Üç aylık dönemlerde kök neden analizi özeti ayrıca raporlanır.

## 9. Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 1.6 | 01.06.2025 | Bayi kaynaklı şikâyetlerde SIK-02 formu ve yanıt süresi tanımlandı; eskalasyon seviyeleri ve iç yetki limitleri güncellendi; kayıt saklama tablosu eklendi. |
| 1.5 | 15.01.2025 | Önem derecesi tanımları ve ara bilgilendirme sıklıkları yeniden düzenlendi. |
| 1.4 | 02.09.2024 | Takip numarası formatı ve mükerrer kayıt kontrolü kuralı eklendi. |
| 1.3 | 01.03.2024 | Kanal listesi güncellendi; mobil uygulama kanalı kapsama alındı. |
