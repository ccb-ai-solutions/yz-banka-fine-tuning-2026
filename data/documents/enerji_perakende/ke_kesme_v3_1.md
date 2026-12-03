---
doc_id: ke_kesme_v3_1
doc_family: ke_kesme
title: Kesme ve Yeniden Bağlama Prosedürü
type: procedure
source: synthetic
company: Kurudere Elektrik Perakende Satış A.Ş. (kurgusal)
version: 3.1
effective_date: 2025-09-01
owner: Alacak Yönetimi Müdürlüğü
generator: deepseek/deepseek-v4.1-flash (evren)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Kesme ve Yeniden Bağlama Prosedürü

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Kurudere Elektrik Perakende Satış A.Ş. abonelerinin borç nedeniyle elektrik enerjisi alımının kesilmesi ve ödeme sonrasında yeniden bağlanması süreçlerinin; talimat hazırlama, onay, dağıtım şirketine iletim, abone bilgilendirmesi ve kayıt adımlarının tek bir usule bağlanmasını sağlamaktır.

Prosedür; mesken, ticarethane, sanayi ve tarımsal sulama abone gruplarının tamamını kapsar. Şebeke, sayaç ve arıza işlerine ilişkin saha faaliyetleri dağıtım şirketinin sorumluluğunda olup bu prosedür yalnızca şirketin kendi iç iş adımlarını, onay yetkilerini ve dağıtım şirketiyle kurulan talimat ilişkisini düzenler. Fatura düzenleme, ödeme kabulü ve gecikmiş borç takibinin fatura tarafına ilişkin ayrıntıları için «Fatura ve Ödeme Rehberi» esas alınır.

Bu prosedür, 01.09.2025 tarihinde yürürlüğe giren 3.1 sürümüyle önceki sürümleri yürürlükten kaldırır.

## 2. Tanımlar

- **Kesme aday listesi:** FaturaPlus üzerinde günlük olarak üretilen, borç nedeniyle kesme işlemine konu edilebilecek abonelerin yer aldığı çalışma listesi.
- **Kesme talimatı:** KES-01 formu ile düzenlenen ve dağıtım şirketine iletilen, abonenin enerji alımının kesilmesine ilişkin resmî talebi.
- **Yeniden bağlama talimatı:** YEN-01 formu ile düzenlenen ve ödeme sonrasında abonenin enerji alımının yeniden açılmasına ilişkin dağıtım şirketine iletilen talebi.
- **YDC kaydı:** Yaşam destek cihazı kullanan abonelerin AboneNet üzerinde işaretlendiği, kesme listesinden otomatik olarak çıkarılmasını sağlayan kayıt.
- **Kesme partisi:** Aynı gün içinde onaylanan ve tek seferde dağıtım şirketine iletilen kesme talimatlarının bütünü.
- **Hatalı kesme:** Şirketin kendi kayıtlarından kaynaklanan bir nedenle, borcu bulunmayan veya kesme engeli olan bir abonenin enerjisinin kesilmesi durumu.
- **TalepMasası:** Abone başvurularının, itirazların ve hatalı kesme bildirimlerinin kaydedildiği müşteri talep yönetim sistemi.
- **Kurudere Online:** Abonelerin ödeme, borç sorgulama ve başvuru yapabildiği online işlem kanalı.

## 3. Genel İlkeler ve Sorumluluklar

Kesme ve yeniden bağlama süreçlerinin sahibi Alacak Yönetimi Müdürlüğüdür. Süreçte Müşteri Hizmetleri Müdürlüğü abone bildirimlerini ve çağrı merkezi yönlendirmelerini, Bilgi Teknolojileri Müdürlüğü sistem entegrasyonlarını ve otomatik filtre kurallarını, Hukuk Müşavirliği ise itiraz ve dava konusu dosyaların değerlendirilmesini yürütür.

Kesme işlemi ancak aşağıdaki koşulların tamamı sağlandığında talimat haline getirilir:

1. Abonenin FaturaPlus üzerinde vadesi geçmiş ve ödenmemiş borcu bulunması,
2. İlgili mevzuatta öngörülen kesme öncesi bildirim süresinin dolmuş ve bildirimin aboneye ulaştığının kayıt altına alınmış olması,
3. Aboneye ait aktif bir itiraz, taksitlendirme, yapılandırma veya YDC kaydının bulunmaması,
4. Abone dosyasında kesme engeli koyan bir mahkeme kararı, tutanak veya idari talimat bulunmaması.

Kesme ve bağlama bedelleri ile kesme öncesi bildirim süreleri ilgili mevzuatla belirlenir; bu prosedürde bu tutar ve süreler için ayrıca iç değer tanımlanmaz. Şirket, mevzuatla belirlenen bedellerin tahsilini ve aboneye yansıtılmasını FaturaPlus üzerinden yürütür.

## 4. Kesme Sürecinin Aşamaları

### 4.1 Kesme Aday Listesinin Oluşturulması

FaturaPlus, her iş günü saat 02:00'de kesme aday listesini üretir. Liste; borç durumu, son ödeme tarihi ve bildirim geçmişi alanlarına göre filtrelenir. Sistem, aşağıdaki kayıtları otomatik olarak listeden çıkarır:

- AboneNet üzerinde YDC işareti bulunan aboneler,
- TalepMasası üzerinde açık statüde itiraz kaydı bulunan aboneler,
- Aktif taksitlendirme veya yapılandırma sözleşmesi olan aboneler,
- Kesme engeli kaydı işlenmiş aboneler.

Listenin üretiminden sonra Alacak Yönetimi Müdürlüğü uzmanı, çıkarılan kayıtların gerekçelerini kontrol eder ve varsa eksik işaretlemeyi aynı gün saat 10:00'a kadar düzeltir. Düzeltme gerekçesi AboneNet üzerinde not alanına yazılır.

### 4.2 Kesme Talimatının Hazırlanması ve Onayı

Onaylanan liste üzerinden KES-01 formu otomatik olarak düzenlenir. Form; abone numarası, adres, abone grubu, borçlu fatura sayısı, bildirim tarihi ve talimat partisi numarasını içerir. Günlük kesme partisi en fazla 1.000 aboneyi kapsayabilir; bu sınırı aşan liste ertesi iş gününe aktarılır ve aktarım gerekçesi parti dosyasına işlenir.

Kesme talimatı aşağıdaki onay matrisine göre imzalanır:

| Parti büyüklüğü | Onaylayan | Azami onay süresi |
|---|---|---|
| 250 aboneye kadar | Alacak Yönetimi Uzmanı | Aynı gün 12:00 |
| 251 – 1.000 abone | Alacak Yönetimi Müdürü | Aynı gün 14:00 |

Onaylanmayan veya eksik bilgi nedeniyle iade edilen talimatlar dağıtım şirketine gönderilmez; kayıt TalepMasası üzerinde "iade" statüsüyle açılır ve sorumlu uzmana atanır.

### 4.3 Talimatın Dağıtım Şirketine İletilmesi

Onaylı kesme partisi, aynı iş günü saat 16:00'a kadar dağıtım şirketine iki kanaldan iletilir: sistemler arası web servis aktarımı ve kesme@kurudere-elektrik.example adresinden gönderilen ıslak imzalı KES-01 dosyası. İki kanal arasında farklılık bulunması halinde ıslak imzalı dosya esas alınır ve fark, Alacak Yönetimi Müdürü tarafından aynı gün kayıt altına alınır.

Kesme gününde abonenin borcunu ödemesi halinde, talimatın geri çekilmesi talebi saat 15:00'a kadar dağıtım şirketine iletilir. Bu saatten sonra yapılan ödemelerde geri çekme talebi oluşturulmaz; aboneye yeniden bağlama süreci hakkında bilgi verilir.

### 4.4 Kesme Sonucunun İşlenmesi

Dağıtım şirketinden gelen kesme sonuçları, 2 iş günü içinde AboneNet üzerindeki abone dosyasına işlenir. Kesme yapılamayan aboneler için gerekçe kodu kaydedilir; aynı gerekçe koduyla üç kez üst üste kesme yapılamaması halinde abone dosyası Alacak Yönetimi Müdürü incelemesine açılır.

## 5. Yaşam Destek Cihazı Kullanan Aboneler

Yaşam destek cihazı kullanan abonelerin enerji alımı, borç durumuna bakılmaksızın bu prosedür kapsamında kesilmez. Abonenin bu kapsamda değerlendirilmesi için aşağıdaki adımlar izlenir:

1. Abone, cihaz kullanımını gösteren ve yetkili sağlık kuruluşundan alınmış raporu Kurudere Online, çağrı merkezi veya elden başvuru yoluyla iletir.
2. Müşteri Hizmetleri, belgeyi KES-02 formuna bağlayarak TalepMasası üzerinde "YDC başvurusu" kategorisiyle kayıt açar.
3. Alacak Yönetimi Müdürlüğü başvuruyu 1 iş günü içinde değerlendirir; belgenin okunaklı ve güncel olması yeterlidir.
4. Kabul edilen başvuruda AboneNet üzerinde YDC işareti açılır ve abone kesme aday listesinden kalıcı olarak çıkarılır.
5. Ret kararı gerekçesiyle birlikte aboneye yazılı olarak bildirilir; abone 30 gün içinde ek belgeyle yeniden başvurabilir.

YDC kaydı, raporun geçerlilik süresi boyunca açık kalır. Rapor süresinin bitiminden 30 gün önce aboneye yenileme hatırlatması gönderilir. Hatırlatmaya rağmen belge yenilenmezse kayıt, Alacak Yönetimi Müdürü onayıyla kapatılır ve aboneye kapanış tarihi bildirilir. YDC kaydı bulunan abonenin dosyası, kayıt açık olduğu sürece hiçbir kesme partisine dahil edilmez; bu durum dağıtım şirketine ayrıca yazılı olarak duyurulur.

## 6. Ödeme Sonrasında Yeniden Bağlama

Abonenin borcunu kapatması ve varsa kesme-bağlama bedelini ödemesi sonrasında yeniden bağlama süreci aşağıdaki gibi yürütülür:

- Ödeme, FaturaPlus'a aynı iş günü saat 15:00'a kadar yansımışsa YEN-01 formu ertesi iş günü saat 12:00'a kadar dağıtım şirketine iletilir.
- Ödemenin saat 15:00'dan sonra yansıması halinde talimat, ödemenin yansıdığı tarihi izleyen 2 iş günü içinde iletilir.
- Ödeme sonrası borç kapama kontrolü FaturaPlus üzerinde otomatik yapılır; kısmi ödeme halinde talimat oluşturulmaz ve aboneye kalan tutar bildirilir.
- Güvence bedelinin borca mahsubu talep edilmişse işlem «Güvence Bedeli Uygulaması» uyarınca yürütülür ve mahsup tamamlanmadan yeniden bağlama talimatı düzenlenmez.

Yeniden bağlama talimatının iletildiği aboneye kısa mesaj ve Kurudere Online üzerinden bildirilir; TalepMasası kaydı kapatılırken talimat numarası ve iletim saati kayda işlenir.

## 7. Hatalı Kesme Bildirimleri

Hatalı kesme bildirimi; abone başvurusu, dağıtım şirketi bildirimi veya iç kontrol sırasında tespit edilebilir. Bildirim, TalepMasası üzerinde KES-03 formu ile kayıt altına alınır ve Alacak Yönetimi Müdürlüğüne atanır.

İnceleme süreci şu şekilde işler:

1. Kayıt, atandığı tarihten itibaren 1 iş günü içinde incelemeye alınır.
2. İnceleme, en geç 5 iş günü içinde sonuçlandırılır ve sonuç aboneye yazılı olarak bildirilir.
3. Hatalı kesme tespit edilirse yeniden bağlama talimatı, inceleme sonucundan bağımsız olarak aynı gün içinde dağıtım şirketine iletilir.
4. Aboneden alınan kesme-bağlama bedeli iade edilir; iade işlemi FaturaPlus üzerinde "iade" kodu ile açılır.
5. Hatalı kesme nedeniyle abonenin uğradığı doğrudan zararın karşılanması talebi, 10.000 TL'ye kadar Alacak Yönetimi Müdürü, bu tutarı aşan kısmı Genel Müdür Yardımcısı onayıyla sonuçlandırılır.
6. Kök neden; ödemenin sisteme yansımaması, abone eşleşmesinde hata veya YDC kaydının görünmemesi başlıklarından biriyle kayda işlenir ve Bilgi Teknolojileri Müdürlüğüne 2 iş günü içinde bildirilir.

Aynı kök nedenden bir takvim çeyreğinde üçten fazla hatalı kesme doğması halinde, Bilgi Teknolojileri Müdürlüğü 10 iş günü içinde düzeltici faaliyet planı hazırlar ve Alacak Yönetimi Müdürlüğüne sunar.

## 8. Abone Bilgilendirmesi

Kesme öncesi bildirim, ilgili mevzuatta öngörülen süre içinde ve abone iletişim bilgilerine göre kısa mesaj, e-posta veya iadeli posta yoluyla yapılır. Bildirim içeriğinde borçlu fatura dönemleri, ödeme için son tarih, kesme işleminin yapılacağı bilgisi, ödeme kanalları, itiraz ve taksitlendirme başvuru yolları ile yaşam destek cihazı kullanan abonelere tanınan hak yer alır.

Bildirim gönderimi FaturaPlus üzerinde tarih ve saat bilgisiyle kayıt altına alınır; kayıt bulunmayan abone için kesme talimatı düzenlenemez. Çağrı merkezi, kesme ve yeniden bağlama konulu aramalarda Müşteri Hizmetleri Müdürlüğünün yayımladığı bilgilendirme metnini kullanır ve aboneyi TalepMasası üzerinde kayıt açmaya yönlendirir.

## 9. Kayıt, Arşiv ve Denetim

Kesme ve yeniden bağlama sürecine ilişkin KES-01, KES-02, KES-03 ve YEN-01 formları ile parti dosyaları, ilgili mevzuatta öngörülen saklama süresinden az olmamak üzere 10 yıl süreyle elektronik ortamda saklanır. Alacak Yönetimi Müdürlüğü, her ayın ilk 5 iş günü içinde önceki aya ait kesme, yeniden bağlama ve hatalı kesme sayılarını içeren iç kontrol raporunu hazırlar ve Genel Müdür Yardımcısına sunar.

## Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 3.1 | 01.09.2025 | Yaşam destek cihazı başvuru ve yenileme adımları ayrı bölüm olarak düzenlendi; hatalı kesme inceleme süreleri ve zarar karşılama onay limiti tanımlandı; onay matrisi parti büyüklüğüne göre yenilendi. |
| 3.0 | 15.03.2024 | Yeniden bağlama talimatı için iç iletim süreleri belirlendi; talimat geri çekme saatine ilişkin kural eklendi. |
| 2.2 | 10.10.2022 | Kesme aday listesinin otomatik filtrelenmesine ilişkin sistem kuralları güncellendi. |
