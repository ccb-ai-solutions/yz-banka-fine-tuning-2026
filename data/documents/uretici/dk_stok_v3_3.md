---
doc_id: dk_stok_v3_3
doc_family: dk_stok
title: Stok ve Depo Yönetimi Prosedürü
type: procedure
source: synthetic
company: Demirkapan Makine Sanayi A.Ş. (kurgusal)
version: 3.3
effective_date: 2025-07-01
owner: Lojistik Müdürlüğü
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Stok ve Depo Yönetimi Prosedürü

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Demirkapan Makine Sanayi A.Ş.'nin Eskişehir ve Konya fabrikalarında stok hareketlerinin, depo yerleşiminin, sayım faaliyetlerinin ve sevkiyat hazırlık süreçlerinin tek bir usule bağlanmasını sağlamaktır. Prosedür; hammadde, yarı mamul, mamul ve yedek parça stoklarının depolanmasını, adreslenmesini, sayılmasını ve sevke hazırlanmasını kapsar.

Bu prosedür, satın alma siparişleri ve tedarikçi seçimi süreçlerini kapsamaz; bu konular ayrı belgelerde düzenlenir. İhracat sevkiyatlarına ilişkin özel hükümler için «İhracat Siparişi ve Sevkiyat Prosedürü», uygunsuz ürünlerin karantinaya alınmasına ilişkin hükümler için «Kalite Kontrol ve Uygunsuz Ürün Prosedürü» esas alınır. Stok faaliyetleri, ilgili mevzuat hükümleri saklı kalmak kaydıyla bu prosedürde belirlenen iç usullere göre yürütülür.

## 2. Tanımlar

- **Depo bölgesi:** Depo alanının mal cinsine ve akış yönüne göre ayrılmış, harf koduyla tanımlanan alt birimi.
- **Adres kodu:** Bir malın depo içindeki konumunu gösteren, bölge, raf, sıra, kat ve kutu numarasından oluşan beş haneli kod.
- **FIFO:** İlk giren ilk çıkar kuralı; stoktan çıkışın giriş tarihi en eski parti üzerinden yapılması.
- **Parti (lot):** Aynı üretim veya kabul grubunda depoya alınan, tek bir giriş tarihi ve parti numarasıyla izlenen mal grubu.
- **Emniyet stoğu:** Talep veya tedarik dalgalanmalarına karşı depoda sürekli bulundurulması gereken asgari miktar.
- **Yeniden sipariş noktası (YSN):** Stok seviyesinin bu değerin altına düşmesi hâlinde ikmal ihtiyacının doğduğunu gösteren miktar.
- **Hareketsiz stok:** Belirlenen süre boyunca hiçbir stok hareketi görmemiş mal.
- **Karantina alanı:** Kalite kontrol kararı bekleyen veya uygunsuzluğu tespit edilmiş malların ayrıldığı bölge.
- **Sayım farkı toleransı:** Sayım sonucu ile sistem kaydı arasında kabul edilebilir kabul edilen azami fark oranı.
- **Sevkiyat hazırlama süresi:** Onaylı siparişin depoda toplanması, paketlenmesi ve sevk evrakının hazırlanması için tanınan süre.
- **DKP-ERP:** Şirketin kurumsal kaynak planlama sistemi.
- **DemirBayi:** Bayi sipariş ve stok sorgulama portalı.
- **ServisTakip:** Servis kayıtlarının tutulduğu sistem.
- **KaliteNet:** Kalite kayıtları ve uygunsuzluk takip sistemi.

## 3. Genel İlkeler ve Sorumluluklar

Stok ve depo faaliyetlerinin yürütülmesinden Lojistik Müdürlüğü sorumludur. Depo sorumluları, mal kabul, yerleştirme, FIFO uygulaması ve sayım hazırlığından; Kalite Güvence Birimi, mal kabul kontrolü ve karantina kararlarından; Finans Müdürlüğü, sayım farklarının mali kayıtlara yansıtılmasından sorumludur.

Tüm stok hareketleri DKP-ERP üzerinde kayıt altına alınır. Sistem dışında yapılan hiçbir çıkış, giriş veya transfer geçerli sayılmaz. Depo personeli, kendi adına tanımlanmış kullanıcı hesabı dışında işlem yapamaz.

## 4. Depo Bölgeleri ve Adresleme

Depolar aşağıdaki bölgelere ayrılmıştır:

| Bölge kodu | Eskişehir | Konya | Kullanım amacı |
|---|---|---|---|
| A | A-01 – A-18 | A-01 – A-10 | Hammadde ve yarı mamul |
| B | B-01 – B-12 | B-01 – B-08 | Mamul ve yedek parça |
| C | C-01 – C-20 | C-01 – C-14 | Sevkiyat toplama alanı |
| D | D-01 – D-06 | — | İhracat paketleme |
| K | K-01 – K-03 | K-01 – K-02 | Karantina |
| H | H-01 – H-02 | H-01 | Hasarlı ve ıskarta |

Adres kodu beş bileşenden oluşur ve DKP-ERP'de zorunlu alandır: bölge kodu, raf numarası, sıra numarası, kat harfi ve kutu numarası. Örnek: B-12-04-C-03. Adres kodu atanmamış mala sistemde stok girişi yapılamaz. Bölge değişikliği yalnızca depo sorumlusunun onayıyla ve sistem üzerinden transfer kaydı açılarak gerçekleştirilir.

Ağırlığı 500 kg'ı aşan veya istiflenemeyen mallar zemin katına, A bölgesinin ilgili rafına yerleştirilir. Yanıcı ve kimyasal malzeme A bölgesinde ayrı bir alt alanda tutulur.

## 5. Mal Kabul ve Yerleştirme

Mal kabul işlemleri, araç randevu saatinden itibaren en geç 4 saat içinde boşaltma ve sayım yapılarak başlatılır. Teslim alınan mal, irsaliye ile karşılaştırılır; miktar ve ambalaj kontrolü depo görevlisi tarafından STO-01 Mal Kabul Formu üzerine kaydedilir.

Kalite kontrolü gerektiren mallar, kabul sahasından doğrudan K bölgesine alınır ve KaliteNet üzerinde kontrol talebi açılır. Kontrol sonucu en geç 2 iş günü içinde bildirilir. Uygun bulunmayan mallar «Kalite Kontrol ve Uygunsuz Ürün Prosedürü» hükümlerine göre işlem görür.

Kabulü tamamlanan mal, aynı gün içinde ve en geç 1 iş günü sonunda adres koduna yerleştirilir; yerleştirme kaydı DKP-ERP'de kapatılır. Parti numarası ve giriş tarihi, mal etiketine (STO-02) basılır. Etiketsiz mal depoya alınmaz.

## 6. İlk Giren İlk Çıkar Kuralı

Stoktan çıkışlar FIFO kuralına göre yapılır. DKP-ERP, çıkış önerisini giriş tarihi en eski partiden başlayarak oluşturur; depo görevlisi bu öneri dışına çıkamaz. Raf önünde birden fazla parti bulunuyorsa eski parti öne alınır, yeni parti arkaya yerleştirilir.

Son kullanma tarihli mallarda FIFO yerine son kullanma tarihi en yakın parti önceliklendirilir. FIFO dışı çıkış ancak Lojistik Müdürünün yazılı onayıyla, gerekçesi STO-03 FIFO İstisna Formu'na işlenerek yapılabilir. İstisnalar aylık olarak Lojistik Müdürlüğünce raporlanır.

## 7. Sayım Faaliyetleri ve Toleranslar

Sayımlar üç seviyede yürütülür:

- Dönemsel sayım: Her ayın son iş günü, A sınıfı stokların tamamı ile B ve C sınıfı stokların seçili lokasyonlarında yapılır.
- Üç aylık sayım: Her çeyreğin son ayında, tüm bölgelerde lokasyon bazlı sayım yapılır.
- Yıllık tam sayım: Her yıl aralık ayının ilk haftasında, iki fabrikada eş zamanlı ve tüm stok kalemlerini kapsayacak şekilde yapılır. Yıllık sayım günü depo giriş ve çıkışlarına kapatılır.

Sayım farkları için kabul edilen toleranslar aşağıdaki gibidir:

| Stok sınıfı | Miktar toleransı | Kalem başına değer toleransı |
|---|---|---|
| A | %0,5 | 15.000 TL |
| B | %1 | 30.000 TL |
| C | %2 | 50.000 TL |

Tolerans içindeki farklar depo sorumlusu ve Lojistik Müdürü onayıyla DKP-ERP'de düzeltilir. Toleransı aşan farklar için STO-04 Sayım Farkı Tutanağı düzenlenir; tutanak Kalite Güvence ve Finans Müdürlüğü görüşüyle Lojistik Müdürlüğüne iletilir ve Genel Müdür onayı aranır. Yıllık sayım sonuçları, sayımın bitiminden itibaren 10 iş günü içinde raporlanır.

## 8. Emniyet Stoğu ve Yeniden Sipariş Noktası

Emniyet stoğu ve yeniden sipariş noktası parametreleri her stok kalemi için DKP-ERP'de tanımlanır. Yeniden sipariş noktası şu şekilde hesaplanır: ortalama günlük tüketim × tedarik süresi (gün) + emniyet stoğu.

Emniyet stoğu, stok sınıfına göre ortalama haftalık tüketimin aşağıdaki katı olarak belirlenir:

| Stok sınıfı | Emniyet stoğu (haftalık tüketim katı) | Parametre gözden geçirme |
|---|---|---|
| A | 4 | Aylık |
| B | 3 | İki aylık |
| C | 2 | Üç aylık |

Parametreler, ServisTakip ve DemirBayi verileri üzerinden talep analizi yapılarak Lojistik Müdürlüğünce güncellenir. Yeni kalem açılışında ve parametre değişikliklerinde Lojistik Müdürü onayı zorunludur. Stok seviyesi yeniden sipariş noktasının altına düşen kalemler, günlük olarak düzenlenen STO-05 Kritik Stok Listesi ile ilgili birimlere bildirilir. Emniyet stoğunun altına inilmesi hâlinde depo sorumlusu aynı gün içinde Lojistik Müdürüne bilgi verir.

## 9. Hasarlı ve Hareketsiz Stok

Hasarlı, kırık veya ambalajı bozulmuş mallar H bölgesine alınır ve DKP-ERP'de hasarlı stok olarak işaretlenir. Hasarlı mal için 5 iş günü içinde onarım, yeniden paketleme veya ıskarta kararı verilir. Iskarta kararı, depo sorumlusu, Kalite Güvence Birimi ve Finans Müdürlüğü temsilcisinden oluşan üç kişilik komisyon tarafından STO-06 Iskarta Tutanağı ile alınır.

Son 180 gün içinde hiçbir çıkış hareketi bulunmayan mal hareketsiz stok, son 365 gün içinde hareket görmeyen mal ölü stok olarak sınıflandırılır. Hareketsiz ve ölü stoklar üç ayda bir Lojistik Müdürlüğünce tespit edilir ve STO-07 Hareketsiz Stok Raporu ile Satış, Üretim Planlama ve Finans birimlerine iletilir. Raporun iletilmesinden itibaren 20 iş günü içinde elden çıkarma, yeniden kullanım veya değer düşüklüğü değerlendirmesi sonuçlandırılır.

## 10. Sevkiyat Hazırlama Süreleri

Sevkiyat hazırlama süreleri sipariş türüne göre aşağıdaki gibidir:

| Sipariş türü | Hazırlama süresi | Ölçüm başlangıcı |
|---|---|---|
| Yurt içi bayi siparişi (standart) | 1 iş günü | DemirBayi üzerinde siparişin onaylanması |
| Yurt içi acil sipariş | 4 saat | Onay ve stok teyidi |
| İhracat sevkiyatı | 3 iş günü | «İhracat Siparişi ve Sevkiyat Prosedürü»ne göre onay |
| Fabrikalar arası transfer | 2 iş günü | Transfer talebinin onaylanması |

Saat 14:00'e kadar onaylanan standart yurt içi siparişler aynı gün sevke hazırlanır; bu saatten sonra onaylananlar ertesi iş günü işleme alınır. Toplama işlemi C bölgesinde yapılır; toplanan mal, sevk irsaliyesi ve STO-08 Sevk Kontrol Listesi ile doğrulanmadan araca yüklenemez. Süre hedeflerine uyum, Lojistik Müdürlüğünce aylık olarak ölçülür ve sapmalar için düzeltici faaliyet açılır.

## 11. Kayıtlar ve Saklama

Mal kabul formları, sayım tutanakları, FIFO istisna formları, ıskarta tutanakları ve sevk kontrol listeleri DKP-ERP üzerinde elektronik olarak saklanır. Basılı düzenlenen belgeler taranarak sisteme yüklenir; asılları depo sorumluluğunda 5 yıl süreyle muhafaza edilir. Kayıtlara erişim yetkisi Lojistik Müdürlüğünce belirlenir.

## 12. İlgili Belgeler ve Mevzuat

- İhracat Siparişi ve Sevkiyat Prosedürü
- Kalite Kontrol ve Uygunsuz Ürün Prosedürü
- STO-01 Mal Kabul Formu, STO-02 Mal Etiketi, STO-03 FIFO İstisna Formu, STO-04 Sayım Farkı Tutanağı, STO-05 Kritik Stok Listesi, STO-06 Iskarta Tutanağı, STO-07 Hareketsiz Stok Raporu, STO-08 Sevk Kontrol Listesi
- İlgili mevzuat

## 13. Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 3.3 | 01.07.2025 | Depo bölgeleri ve adresleme düzeni yeniden tanımlandı; sayım toleransları stok sınıfına göre ayrıştırıldı; emniyet stoğu parametreleri ve sevkiyat hazırlama süreleri güncellendi. |
