---
doc_id: mk_hesap_kapatma_v1_3
doc_family: mk_hesap_kapatma
title: Hesap Kapatma ve Bakiye İadesi Prosedürü
type: procedure
source: synthetic
company: Mavikanat Ödeme ve Elektronik Para A.Ş. (kurgusal)
version: 1.3
effective_date: 2025-11-01
owner: Müşteri Operasyonları
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Hesap Kapatma ve Bakiye İadesi Prosedürü

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Mavikanat Ödeme ve Elektronik Para A.Ş. nezdindeki kullanıcı hesaplarının kullanıcı talebiyle veya kuruluş kararıyla kapatılması, kalan bakiyenin iadesi, hesaba bağlı MaviKart ön ödemeli kartların iptali ve hareketsiz hesapların yönetimine ilişkin iç süreçleri, sorumlulukları, onay yetkilerini ve iç süreleri belirlemektir.

Bu prosedür; Mavikanat Cüzdan bireysel kullanıcı hesaplarını, MaviKart ön ödemeli kart hesaplarını ve MaviPOS Panel üzerinden erişilen üye işyeri hesaplarının kapatma taleplerini kapsar. Üye işyeri hesaplarında kapatma talebi, Üye İşyeri Yönetimi birimiyle birlikte yürütülür; üye işyeri sözleşmesinin sona ermesine ilişkin hükümler saklıdır.

Belge sahibi birim Müşteri Operasyonları'dır. Bu prosedür 01.11.2025 tarihinde yürürlüğe girmiştir ve yürürlük tarihinden itibaren yapılan tüm kapatma işlemlerine uygulanır. Kapatma işlemlerinde ilgili mevzuat hükümleri ile bu prosedür birlikte dikkate alınır; prosedürde yer almayan hususlarda Müşteri Operasyonları yöneticisi karar verir.

## 2. Tanımlar

- **Mavikanat Cüzdan:** Kullanıcıların mobil uygulama üzerinden eriştiği, ödeme ve elektronik para bakiyesi tutulan ana hesap.
- **MaviKart:** Hesaba bağlı olarak düzenlenen, fiziki veya sanal biçimde kullanılabilen ön ödemeli kart.
- **MaviPOS Panel:** Üye işyerlerinin işlem, mutabakat ve hesap işlemlerini yürüttüğü kurumsal panel.
- **İşlemGözü:** İşlemlerin anlık olarak izlendiği, şüpheli işlem ve bloke uyarılarının üretildiği işlem izleme sistemi.
- **DestekMasası:** Kullanıcı talep ve itirazlarının kayıt altına alındığı ve durum takibinin yapıldığı müşteri talep yönetim sistemi.
- **Hesap:** Kullanıcı adına açılmış Mavikanat Cüzdan hesabı ile bu hesaba bağlı elektronik para bakiyesini ifade eder.
- **Bakiye:** Kapatma talebinin alındığı anda hesapta bulunan, bloke edilmemiş ve iadeye konu edilebilir tutar.
- **Bloke:** İlgili mevzuat, İşlemGözü uyarısı veya açık itiraz nedeniyle bakiyenin bir kısmı ya da tamamı üzerinde işlem yapılmasının kısıtlanması.
- **Açık itiraz:** DestekMasası'nda "İtiraz – Açık" veya "İncelemede" statüsünde bulunan, henüz sonuçlandırılmamış kullanıcı başvurusu.
- **Hareketsiz hesap:** Son on iki ay içinde kullanıcı kaynaklı hiçbir işlem gerçekleşmemiş ve bakiyesi bulunan hesap.
- **HK-01:** Hesap kapatma talep formu; yazılı kanal ve üye işyeri başvurularında kullanılan standart form.
- **HK-02:** Kapatma itiraz formu; kuruluş tarafından kapatılan hesaplara yapılan itirazlarda kullanılır.
- **İş günü:** Cumartesi, pazar ve resmî tatil günleri hariç, kuruluşun İstanbul genel müdürlüğünün çalıştığı günler.

## 3. Kapatma Kanalları

### 3.1 Mavikanat Cüzdan uygulaması

Kullanıcı, uygulamada "Ayarlar > Hesabım > Hesabımı Kapat" adımlarını izleyerek kapatma talebi oluşturabilir. Talep, oluşturulduğu anda DestekMasası'na "Kapatma – Yeni" statüsüyle düşer ve talep numarası kullanıcıya gösterilir. Uygulama üzerinden gelen taleplerde ek belge istenmez; kimlik doğrulama kayıtlı telefon numarasına gönderilen tek kullanımlık şifre ile yapılır.

### 3.2 DestekMasası web formu

Kullanıcı, DestekMasası üzerindeki kapatma formunu doldurarak talep iletebilir. Bu kanalda HK-01 formunun sistem içi karşılığı otomatik oluşturulur. Formda hesap numarası, iade edilecek tutarın aktarılacağı IBAN ve kapatma gerekçesi zorunludur.

### 3.3 Çağrı merkezi

Çağrı merkezi kapatma işlemini doğrudan gerçekleştiremez; yalnızca talep kaydı açar ve kullanıcıyı uygulama veya web formuna yönlendirir. Kullanıcı yönlendirmeye rağmen yazılı kanal kullanamıyorsa çağrı merkezi, kimlik doğrulamasının ardından HK-01 formunu çağrı kaydı üzerinden açar ve kaydı Müşteri Operasyonları kuyruğuna aktarır.

### 3.4 Yazılı başvuru

Kullanıcı, ıslak imzalı dilekçe ve kimlik belgesi fotokopisiyle kuruluşun genel müdürlük adresine veya kayıtlı elektronik posta adresine başvurabilir. Yazılı başvurular, evrak kayıt birimince taranarak aynı gün içinde DestekMasası'na HK-01 kodu ile işlenir.

### 3.5 Üye işyeri hesapları

Üye işyeri hesaplarının kapatılmasına ilişkin talepler MaviPOS Panel üzerinden alınır. Talep, Müşteri Operasyonları ve Üye İşyeri Yönetimi tarafından ortaklaşa değerlendirilir; kapatma kararı iki birimin yöneticilerinin onayıyla verilir.

## 4. Kapatma Öncesi Kontroller

Müşteri Operasyonları, talebin alınmasını izleyen en geç bir iş günü içinde aşağıdaki kontrolleri tamamlar. Kontroller tamamlanmadan hiçbir hesap kapatılamaz.

### 4.1 Kimlik ve yetki doğrulama

Hesap sahibinin kimliği, kayıtlı telefon numarası üzerinden tek kullanımlık şifre ile doğrulanır. İade talebinin üçüncü bir kişi adına yapıldığına dair bir belirti varsa işlem durdurulur ve canlı görüntülü doğrulama yapılması istenir. Doğrulama tamamlanana kadar talep "Kapatma – Beklemede" statüsünde tutulur.

### 4.2 Bekleyen işlemler

İşlemGözü ve Mavikanat Cüzdan üzerinden hesapta provizyon almış, mutabakatı tamamlanmamış veya iptal edilmemiş işlem bulunup bulunmadığı kontrol edilir. Bekleyen işlem varsa kapatma işlemi, işlemin sonuçlanmasına kadar bekletilir; bu süre kural olarak üç iş gününü aşamaz. Süre sonunda işlem hâlâ açıksa Müşteri Operasyonları yöneticisi durumu değerlendirir ve gerekirse provizyonun iptali için ilgili birime talimat verir.

### 4.3 Açık itirazlar

DestekMasası'nda açık itiraz kaydı bulunan hesaplarda kapatma talebi "Kapatma – İtiraz Bekliyor" statüsüne alınır. İtiraz sonuçlandırılmadan hesap kapatılmaz ve bakiye iadesi yapılmaz. İtiraz sonucunda kullanıcı lehine bir düzeltme yapılırsa bakiye güncellenerek iade süreci yeniden başlatılır.

### 4.4 Blokeler

İlgili mevzuat gereği konulmuş blokeler ile İşlemGözü tarafından üretilen blokeler kapatma öncesinde kontrol edilir. Bloke bulunan hesaplarda yalnızca bloke dışındaki bakiye iade edilebilir; bloke kaldırılmadan hesap kapatılamaz. Blokenin kaldırılması Uyum biriminin onayına bağlıdır.

### 4.5 Bağlı ürün ve talimatlar

Hesaba bağlı MaviKart bulunup bulunmadığı, otomatik fatura ödeme talimatı, düzenli ödeme talimatı ve üye işyeri abonelikleri kontrol edilir. Bu talimatlar kullanıcıya bildirilerek kapatma öncesinde iptal edilir; kullanıcı iptal talebini onaylamazsa kapatma işlemi yapılmaz.

### 4.6 Kontrol sonucu

Kontroller sonucunda talep "Kapatmaya Uygun" statüsüne alınır ve iade adımına geçilir. Uygun olmayan talepler gerekçesiyle birlikte kullanıcıya bildirilir ve talep kapatılır.

## 5. Bakiye İadesi

### 5.1 İade yöntemleri

Bakiye, kullanıcının kendi adına kayıtlı banka hesabına aktarılır. İade yöntemleri ve iç süreleri aşağıdaki tabloda belirtilmiştir.

| İade yöntemi | Koşul | İç süre | Sorumlu birim |
|---|---|---|---|
| IBAN'a havale | Hesap sahibiyle aynı adı taşıyan banka hesabı | Talimat onayından itibaren iki iş günü | Müşteri Operasyonları |
| Kayıtlı banka kartına iade | Son altı ay içinde işlem yapılmış kart | Talimat onayından itibaren üç iş günü | Müşteri Operasyonları |
| MaviKart bakiyesinin cüzdana aktarımı | Kart iptali sonrası kalan tutar | Bir iş günü | Kart Operasyonları |

Nakit iade yapılmaz. İade tutarı on TL'nin altındaysa yalnızca IBAN'a havale yöntemi kullanılır.

### 5.2 İç süreler ve onay yetkileri

Kapatma talebinin alınmasından iade talimatının oluşturulmasına kadar geçen toplam iç süre beş iş günüdür. Bu süreye bankalar arası aktarım ve kart kuruluşlarının yansıtma süreleri dâhil değildir.

İade tutarına göre onay yetkisi aşağıdaki gibidir:

| İade tutarı | Onay mercii |
|---|---|
| 5.000 TL ve altı | Müşteri Operasyonları uzmanı |
| 5.000 TL üzeri – 50.000 TL ve altı | Müşteri Operasyonları yöneticisi |
| 50.000 TL üzeri | Genel Müdür Yardımcısı |

### 5.3 Ücret ve mahsuplar

Kapatma nedeniyle yapılan iadeye, «Bireysel Kullanıcı Ücret Tarifesi»nde yer alan iade ücreti uygulanır ve tutar bakiyeden mahsup edilir. Hesapta ücret tarifesinden kaynaklanan ödenmemiş borç varsa bu tutar da iade öncesinde mahsup edilir. Mahsup sonrası kalan tutar kullanıcıya iade edilir; mahsup nedeniyle bakiye sıfırlanırsa iade yapılmaz ve durum kullanıcıya yazılı olarak bildirilir.

### 5.4 İade edilemeyen bakiyeler

Kullanıcının IBAN bilgisini iletmemesi veya ilettiği IBAN'ın kullanıcı adına olmaması nedeniyle iade yapılamıyorsa talep "İade – Bilgi Bekleniyor" statüsünde tutulur ve kullanıcıya iki iş günü içinde bildirim yapılır. Bu durumda bakiye, hesap kapatılmaksızın bekletilir.

## 6. Bağlı MaviKart'ların İptali

Hesap kapatma talebi onaylandığında, hesaba bağlı tüm fiziki ve sanal MaviKart'lar aynı gün içinde kullanıma kapatılır. Kart iptaline ilişkin usul ve tarafların yükümlülükleri bakımından «MaviKart Ön Ödemeli Kart Ürün Koşulları» uygulanır.

Kart iptali Kart Operasyonları tarafından bir iş günü içinde tamamlanır. Kart üzerinde bulunan bakiye, iptal işleminin tamamlanmasını izleyen bir iş günü içinde cüzdan bakiyesine aktarılır ve iade tutarına eklenir. Ek kart bulunması hâlinde kart sahibine ayrıca bildirim yapılır; ek kart bakiyesi ana hesap bakiyesine aktarılır.

Kart iptalinin ardından kartla ilişkili otomatik ödeme talimatları iptal edilir ve kart bilgileri kullanıcı arayüzünden kaldırılır.

## 7. Hareketsiz Hesaplar

Son on iki ay içinde kullanıcı kaynaklı işlem gerçekleşmemiş hesaplar, ayın ilk iş gününde çalıştırılan toplu kontrol ile hareketsiz olarak işaretlenir. Bakiyesi bulunmayan hareketsiz hesaplar, kullanıcıya bir iş günü öncesinde bilgilendirme yapılarak otomatik olarak kapatılır.

Bakiyesi bulunan hareketsiz hesaplarda kullanıcıya e-posta ve kısa mesaj yoluyla, hesabın hareketsiz olduğu ve kapatılacağı bildirilir. Bildirim tarihinden itibaren otuz gün içinde hesapta kullanıcı kaynaklı bir işlem gerçekleşmezse hesap kapatılır ve bakiye, kayıtlı IBAN'a iade edilir. Kayıtlı IBAN bulunmaması hâlinde bakiye, kullanıcının başvurusuna kadar kuruluşun emanet hesabında izlenir; kullanıcı başvurduğunda iade süreci bu prosedürün 5. maddesine göre yürütülür.

## 8. Kuruluş Tarafından Kapatma

### 8.1 Gerekçeler

Kuruluş aşağıdaki hâllerde hesabı kendiliğinden kapatabilir:

- Kullanıcının ürün koşullarını veya çerçeve sözleşmeyi esaslı biçimde ihlal etmesi,
- Kimlik veya gelir bilgilerinin gerçeğe aykırı ya da tahrif edilmiş belgelere dayandığının tespit edilmesi,
- İşlemGözü tarafından kritik risk uyarısı üretilmesi ve Uyum biriminin kapatma yönünde görüş bildirmesi,
- İlgili mevzuat gereği hesabın kapatılmasının zorunlu olması,
- Hesabın ücret tarifesinden doğan borcunun otuz gün boyunca ödenmemesi.

Kapatma kararı, Müşteri Operasyonları yöneticisi ile Uyum biriminin ortak onayıyla alınır. İlgili mevzuat gereği derhal kapatılması gereken hâllerde Uyum biriminin tek başına onayı yeterlidir.

### 8.2 Kullanıcıya bildirim

Kapatma kararı kullanıcıya, kapatma tarihinden en az beş iş günü önce e-posta ve kısa mesaj yoluyla bildirilir. Bildirimde kapatma gerekçesi, kalan bakiyenin iade yöntemi ve itiraz hakkı yer alır. Derhal kapatılması gereken hâllerde bildirim kapatma ile eş zamanlı yapılır; gerekçe en geç üç iş günü içinde ayrıca yazılı olarak iletilir.

### 8.3 İtiraz

Kullanıcı, kapatma kararına karşı bildirimin kendisine ulaşmasından itibaren on iş günü içinde DestekMasası üzerinden HK-02 formu ile itiraz edebilir. İtiraz, Müşteri Operasyonları yöneticisi, Uyum birimi temsilcisi ve Hukuk birimi temsilcisinden oluşan üç kişilik komisyon tarafından en geç on iş günü içinde karara bağlanır. İtiraz kabul edilirse hesap yeniden açılır; reddedilirse karar gerekçesiyle birlikte kullanıcıya yazılı olarak bildirilir.

## 9. Kayıt ve Raporlama

Kapatma talepleri, kontroller, onaylar ve iade talimatları DestekMasası ile İşlemGözü üzerinde kayıt altına alınır. Müşteri Operasyonları, her ayın ilk on iş günü içinde kapatılan hesap sayısı, ortalama kapatma süresi, iade edilen toplam tutar ve kuruluş tarafından kapatılan hesap sayısını içeren raporu Genel Müdür Yardımcısına sunar. Raporların saklanmasından Müşteri Operasyonları sorumludur.

## Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 1.0 | 15.03.2023 | Prosedürün ilk yayımlanması |
| 1.1 | 02.10.2023 | Hareketsiz hesaplara ilişkin bölüm eklendi |
| 1.2 | 12.06.2024 | İade yöntemleri ve onay yetkileri tablolaştırıldı |
| 1.3 | 01.11.2025 | Kuruluş tarafından kapatma, itiraz komisyonu ve raporlama hükümleri yeniden düzenlendi |
