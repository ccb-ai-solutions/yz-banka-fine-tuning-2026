---
doc_id: dk_geri_cagirma_v2_1
doc_family: dk_geri_cagirma
title: Ürün Geri Çağırma Prosedürü
type: procedure
source: synthetic
company: Demirkapan Makine Sanayi A.Ş. (kurgusal)
version: 2.1
effective_date: 2025-10-15
owner: Kalite Güvence Müdürlüğü
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Ürün Geri Çağırma Prosedürü

## 1. Amaç ve Kapsam

Bu prosedürün amacı, Demirkapan Makine Sanayi A.Ş. tarafından üretilen ve piyasaya arz edilen yedek parçalarda güvenlik, uygunluk veya performans açısından risk oluşturan durumların tespiti hâlinde; ürünlerin piyasadan hızlı, izlenebilir ve kayıt altına alınmış biçimde toplanmasını, gerektiğinde değiştirilmesini ve sürecin kapanış raporuyla sonuçlandırılmasını düzenlemektir.

Bu prosedür; Eskişehir ve Konya fabrikalarında üretilen tüm nihai ürünleri, yurt içindeki 230 bayi kanalıyla satılan ürünleri ve 18 ülkeye yapılan ihracat kapsamındaki sevkiyatları kapsar. Hammadde, yarı mamul ve üretim süreci kaynaklı uygunsuzlukların rutin değerlendirmesi «Kalite Kontrol ve Uygunsuz Ürün Prosedürü» kapsamında yürütülür; söz konusu prosedürde yer alan değerlendirme sonucu bu prosedürün 3. bölümündeki başlatma koşullarından birini karşılıyorsa süreç bu prosedüre devredilir.

Garanti kapsamı, garanti süresi ve servis yükümlülüklerine ilişkin hususlar «Ürün Garanti ve Servis Koşulları» belgesinde düzenlenmiştir; bu prosedür yalnızca geri çağırma sürecine özgü işleyişi tanımlar.

## 2. Tanımlar

- **Geri Çağırma:** Bir ürün grubunun piyasadan toplanması, kullanımının durdurulması, değiştirilmesi veya güvenli hâle getirilmesi amacıyla yürütülen planlı faaliyetler bütünü.
- **Geri Çağırma Kurulu (Kurul):** Geri çağırma kararını değerlendiren ve süreci yöneten, 5. bölümde bileşimi tanımlanan kurul.
- **Etki Sahası:** Geri çağırma kararına konu ürünlerin üretim tarihi, lot ve seri numarası bilgileri üzerinden belirlenen; fabrika stoku, sevkiyat, bayi stoku ve son kullanıcı elindeki ürünleri kapsayan toplam adet.
- **Lot Numarası:** Üretim emri bazında verilen ve DKP-ERP üzerinde üretim kaydıyla eşleştirilen izleme numarası.
- **Seri Numarası:** Nihai ürün üzerine kalıcı olarak işlenen, tekil ürünü tanımlayan numara.
- **Toplama Oranı:** Geri çağrılan ürün adedinin, etki sahasındaki toplam ürün adedine oranı.
- **Kapanış Raporu:** Geri çağırma sürecinin sonuçlarını, toplama oranını ve alınan düzeltici faaliyetleri belgeleyen GC-06 kodlu rapor.
- **Kritik Uygunsuzluk:** Kullanıcı güvenliğini doğrudan etkileyen, yaralanma veya ciddi maddi hasar riski doğuran uygunsuzluk.

## 3. Geri Çağırmayı Başlatan Durumlar

Aşağıdaki durumlardan birinin tespiti hâlinde geri çağırma değerlendirmesi zorunlu olarak başlatılır:

1. KaliteNet üzerinde kayıtlı saha şikâyetlerinde aynı ürün ailesine ait 30 gün içinde üç veya daha fazla kritik uygunsuzluk bildirimi oluşması.
2. ServisTakip kayıtlarında aynı lot numarasına bağlı üç veya daha fazla işlev kaybı vakasının doğrulanması.
3. «Kalite Kontrol ve Uygunsuz Ürün Prosedürü» kapsamında yapılan değerlendirmede, sevk edilmiş ürünlerde kritik uygunsuzluk tespit edilmesi.
4. Üretim sonrası yapılan numune veya dayanıklılık testlerinde, sevk edilmiş lotları da kapsayan sistematik bir sapmanın belirlenmesi.
5. İlgili mevzuat kapsamında resmî makamlardan gelen bildirim, uyarı veya inceleme talebi.
6. İhracat yapılan ülkelerdeki yetkili kuruluşlardan gelen güvenlik bildirimi.

Tespiti yapan birim, en geç 4 saat içinde GC-01 Geri Çağırma Bildirim Formu'nu doldurarak Kalite Güvence Müdürlüğüne iletir. Kalite Güvence Müdürlüğü, bildirimin ardından 8 saat içinde ön değerlendirmeyi tamamlar ve Kurulu toplantıya çağırır.

## 4. Risk Sınıfları

Geri çağırma kararına konu ürünler, aşağıdaki risk sınıflarından birine atanır. Sınıf ataması Kurul tarafından yapılır ve GC-03 Geri Çağırma Karar Tutanağı'na işlenir.

| Sınıf | Tanım | Kurul toplanma süresi | Karar süresi | Bayi bildirim süresi | Son kullanıcı bildirim süresi | Toplama süresi | Asgari toplama oranı |
|---|---|---|---|---|---|---|---|
| R1 – Kritik | Kritik uygunsuzluk; yaralanma veya ciddi hasar riski | 8 saat | 24 saat | Karardan itibaren 4 saat | Karardan itibaren 24 saat | 15 iş günü | %95 |
| R2 – Yüksek | İşlev kaybı veya güvenlik riski oluşturma potansiyeli | 1 iş günü | 3 iş günü | Karardan itibaren 8 saat | Karardan itibaren 3 iş günü | 30 iş günü | %90 |
| R3 – Orta | Performans sapması; güvenlik riski bulunmayan uygunsuzluk | 3 iş günü | 5 iş günü | Karardan itibaren 2 iş günü | Karardan itibaren 10 iş günü | 45 iş günü | %85 |

Süreler, Kurul kararının GC-03 formuna işlendiği anda başlar. R1 sınıfındaki bir ürünün sınıfı, ancak Kurulun gerekçeli kararı ve Genel Müdür onayıyla düşürülebilir; yükseltme için Kalite Güvence Müdürünün onayı yeterlidir.

## 5. Geri Çağırma Kurulu ve Karar Süreci

Kurul aşağıdaki üyelerden oluşur:

- Kalite Güvence Müdürü (Kurul Başkanı)
- Üretim Müdürü
- Araştırma ve Geliştirme Müdürü
- Satış Sonrası Hizmetler Müdürü
- Tedarik Zinciri ve Lojistik Müdürü
- Hukuk Müşaviri
- İlgili fabrika müdürü (Eskişehir veya Konya)

Kurul, 4. bölümdeki süreler içinde toplanır; zorunlu hâllerde toplantı elektronik ortamda yapılabilir ve kararlar elektronik imza ile alınabilir. Karar yeter sayısı, üye tam sayısının salt çoğunluğudur; oyların eşitliği hâlinde Başkanın oyu yön belirleyicidir.

Kurul kararında aşağıdaki hususlar yer alır: risk sınıfı, etki sahası adetleri, geri çağırma kapsamı (stok dondurma, saha toplama veya her ikisi), değişim yöntemi, bildirim kanalları ve sorumlu birimler.

Onay yetkisi aşağıdaki gibidir:

| Kararın kapsamı | Onay mercii |
|---|---|
| R3 sınıfı geri çağırma | Kalite Güvence Müdürü |
| R2 sınıfı geri çağırma | Kurul kararı ve Genel Müdür onayı |
| R1 sınıfı geri çağırma | Kurul kararı, Genel Müdür onayı; Yönetim Kuruluna 24 saat içinde bilgi verilir |
| Tahmini maliyeti 300.000 TL'ye kadar olan süreç | Kalite Güvence Müdürü |
| Tahmini maliyeti 300.000 TL – 1.500.000 TL arası | Genel Müdür |
| Tahmini maliyeti 1.500.000 TL üzeri | Yönetim Kurulu |

Kurul, etki sahası analizini GC-02 Etki Sahası Analiz Formu ile belgelendirir ve karar tutanağına ekler. Resmî makamlara yapılacak bildirimler, ilgili mevzuatta öngörülen usul ve süreler çerçevesinde Hukuk Müşavirliği koordinasyonunda Kalite Güvence Müdürlüğü tarafından gerçekleştirilir.

## 6. Bildirim Kanalları ve Süreleri

Bildirimler, 4. bölümdeki süreler içinde ve aşağıdaki kanallar üzerinden yapılır:

- **Bayiler:** DemirBayi portalı üzerinden yayımlanan geri çağırma duyurusu ve GC-04 Bayi Bilgilendirme Formu'nun bayi kayıtlı e-posta adresine gönderilmesi. Duyuru yayımlandığı anda bayilerin ilgili ürün stokları portal üzerinden otomatik olarak satışa kapatılır.
- **Son kullanıcılar:** ServisTakip sisteminde kayıtlı iletişim bilgileri üzerinden kısa mesaj ve e-posta; ayrıca şirketin kurumsal internet sitesinde geri çağırma duyuru sayfası. R1 sınıfında ayrıca yetkili servis noktaları üzerinden telefonla bilgilendirme yapılır.
- **Yetkili servisler:** ServisTakip üzerinden açılan görev kaydı ve teknik bilgi notu.
- **İhracat müşterileri:** İlgili ülke distribütörüne doğrudan e-posta ve sipariş sorumlusu kanalıyla yazılı bildirim.

Bildirim metinlerinde ürün adı, lot ve seri numarası aralığı, uygunsuzluğun niteliği, kullanıcının yapması gerekenler ve iletişim kanalı yer alır. Bildirim metinleri Satış Sonrası Hizmetler Müdürlüğü tarafından hazırlanır, Kalite Güvence Müdürlüğü ve Hukuk Müşavirliği onayından sonra yayımlanır. Bayilerin, duyurunun ardından 1 iş günü içinde GC-04 formunu doldurarak stok ve satış bilgilerini DemirBayi portalına işlemesi zorunludur.

## 7. Lot ve Seri Numarasıyla İzlenebilirlik

Her nihai ürün, üretim emriyle eşleştirilmiş bir lot numarası ve tekil bir seri numarası taşır. Lot numarası DKP-ERP üzerinde üretim tarihi, vardiya, kullanılan hammadde partisi ve kalite kontrol kaydıyla ilişkilendirilir; seri numarası sevkiyat kaydıyla eşleştirilir.

Etki sahası analizi kapsamında aşağıdaki kayıtlar esas alınır:

- DKP-ERP üretim ve sevkiyat kayıtları (lot–seri eşleşmesi, sevk tarihi, alıcı bayi veya müşteri)
- DemirBayi portalı stok ve satış hareketleri
- ServisTakip değişim ve onarım kayıtları
- KaliteNet uygunsuzluk ve şikâyet kayıtları

Kalite Güvence Müdürlüğü, kararın ardından etki sahasındaki ürünlerin fabrika stoku, transit sevkiyat, bayi stoku ve son kullanıcı elindeki dağılımını 2 iş günü içinde (R1 sınıfında 8 saat içinde) çıkarır. İzlenebilirlik kayıtları, geri çağırma sürecinin kapanışından itibaren 10 yıl süreyle KaliteNet üzerinde saklanır. Seri numarası okunamayan veya kaydı bulunamayan ürünler, sevk tarihi aralığına göre değerlendirilerek etki sahasına dâhil edilir.

## 8. Ürünlerin Toplanması, Değişimi ve Maliyetler

Toplama faaliyeti, Kurul kararında belirlenen kapsam doğrultusunda Tedarik Zinciri ve Lojistik Müdürlüğü koordinasyonunda yürütülür. Bayiler, satışa kapatılan ürünleri ayrı bir alanda etiketleyerek muhafaza eder ve toplama listesini DemirBayi portalına işler.

Toplanan ürünlerin değişimi aşağıdaki esaslara göre yapılır:

- Geri çağrılan ürünlerin yerine, aynı teknik özelliklere sahip güncel revizyon ürünü verilir.
- Değişim işlemi ServisTakip üzerinden GC-05 Toplama ve Değişim Takip Formu ile kayıt altına alınır; her hareket lot ve seri numarasıyla eşleştirilir.
- Son kullanıcıya ulaşan ürünlerde değişim, yetkili servis noktaları veya bayi kanalıyla ücretsiz olarak gerçekleştirilir.
- Toplanan ürünler hurdaya ayrılır veya teknik değerlendirme sonucunda yeniden işleme alınır; her iki durum da KaliteNet üzerinde kayıt altına alınır.

Geri çağırma kapsamındaki ürünlerin toplanmasına ilişkin nakliye, depolama, değişim ve imha maliyetleri şirket tarafından karşılanır; bayiden veya son kullanıcıdan bedel talep edilmez. Ürünün garanti kapsamı dışında olması, geri çağırma kapsamındaki değişim hakkını ortadan kaldırmaz. Garanti kapsamına ilişkin diğer hususlar «Ürün Garanti ve Servis Koşulları» belgesine göre değerlendirilir.

Bayilerin toplama süresi içinde iade etmediği ürünler için bayi cari hesabına, ürün bedeli tutarında borç kaydı DKP-ERP üzerinden oluşturulur; kayıt, ürünün iadesiyle birlikte kapatılır.

## 9. Kayıtlar ve Kapanış Raporu

Geri çağırma sürecine ilişkin tüm formlar (GC-01, GC-02, GC-03, GC-04, GC-05) ve yazışmalar KaliteNet üzerinde geri çağırma dosyasında toplanır.

Toplama süresinin sona ermesinin ardından Kalite Güvence Müdürlüğü, 10 iş günü içinde GC-06 Kapanış Raporu'nu hazırlar. Rapor aşağıdaki bilgileri içerir:

- Risk sınıfı ve karar tarihi
- Etki sahası adetleri ve toplama oranı
- Toplanan, değiştirilen ve ulaşılamayan ürün adetleri
- Bildirim kanalları ve bildirim tarihleri
- Maliyet özeti
- Kök neden analizi ve düzeltici faaliyetler

Kapanış raporu, asgari toplama oranının sağlanması hâlinde Kalite Güvence Müdürü tarafından onaylanarak kapatılır. Asgari toplama oranına ulaşılamaması hâlinde Kurul, ulaşılamayan ürünler için ek bildirim veya saha taraması kararı alır ve toplama süresini en fazla bir kez olmak üzere 15 iş günü uzatabilir. Kapanış raporu, onay tarihinden itibaren 10 yıl süreyle saklanır ve yıllık kalite yönetim gözden geçirme toplantısına girdi olarak sunulur.

## 10. Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 2.1 | 15.10.2025 | Risk sınıflarına göre bildirim ve toplama süreleri yeniden düzenlendi; Kurul onay yetkisi ve maliyet limitleri güncellendi; kapanış raporu içeriği genişletildi. |
| 2.0 | 03.02.2025 | Prosedür, «Kalite Kontrol ve Uygunsuz Ürün Prosedürü» ile uyumlu bölüm düzenine göre yeniden yapılandırıldı. |
| 1.0 | 12.09.2023 | İlk yayın. |
