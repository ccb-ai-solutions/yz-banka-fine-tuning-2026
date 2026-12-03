---
doc_id: dk_bayi_kredi_v2_0
doc_family: dk_bayi_kredi
title: Bayi Kredi Limiti ve Tahsilat Politikası
type: policy
source: synthetic
company: Demirkapan Makine Sanayi A.Ş. (kurgusal)
version: 2.0
effective_date: 2026-01-01
owner: Finans – Kredi ve Tahsilat Müdürlüğü
generator: deepseek/deepseek-v4.1-flash (evren; requested mimo-v2.6-pro)
notes: Kurgusal şirket — eğitim verisi için yapay zekâ ile üretilmiştir.
---

# Bayi Kredi Limiti ve Tahsilat Politikası

## 1. Amaç ve Kapsam

Bu politika, Demirkapan Makine Sanayi A.Ş.'nin yurt içi bayilerine yönelik kredi limitlerinin belirlenmesi, teminatlandırılması, izlenmesi ve vadesi geçen alacakların yönetilmesine ilişkin esasları düzenler. Amaç; satış hacmini korurken alacak riskini ölçülebilir, denetlenebilir ve tüm bayiler için tutarlı bir çerçevede sınırlamaktır.

Bu politika, DemirBayi portalı üzerinden sipariş veren tüm yurt içi bayileri ve bayi hesabına sevkiyat yapan tüm satış kanallarını kapsar. İhracat müşterileri, doğrudan satış yapılan kamu kurumları ve yetkili servislerin yedek parça alımları bu politikanın dışındadır; bu gruplar için ilgili mevzuat ve ayrı iç düzenlemeler uygulanır.

Politikanın uygulanmasından Finans – Kredi ve Tahsilat Müdürlüğü sorumludur. Satış, Sevkiyat, Hukuk Müşavirliği ve Bilgi Teknolojileri birimleri bu politikada tanımlanan kontrol adımlarına katılır.

## 2. Tanımlar

- **Bayi:** DemirBayi portalında tanımlı, sözleşmeli yurt içi satış noktası.
- **Kredi limiti:** Bir bayinin vadesiz açık hesap bakiyesi ile vadesi gelmemiş faturaları toplamının üst sınırı.
- **Açık hesap bakiyesi:** DKP-ERP üzerinde bayi cari hesabında izlenen, tahsil edilmemiş fatura tutarları toplamı.
- **Teminat:** Bayinin kredi limitine karşılık şirkete sunduğu, bu politikada kabul edilen güvence.
- **Teminat oranı:** Teminatın, kabul katsayısı uygulandıktan sonra kredi limitine oranı.
- **Standart vade:** Fatura düzenlenme tarihinden itibaren geçerli olan ödeme süresi.
- **Gecikme günü:** Faturanın standart vade bitimini takip eden takvim günü sayısı.
- **Limit aşımı:** Yeni siparişin onaylanması hâlinde kredi limitinin aşılacağı durum.
- **Risk Grubu:** Aynı ortaklık yapısına veya birbirine kefalet ilişkisiyle bağlı bayilerin, limitlerinin birlikte değerlendirildiği grup.
- **BK-01 / BK-02 / BK-03 / BK-04 / BK-05:** Sırasıyla limit başvuru, teminat bildirim, limit artırım, limit aşımı onay ve yazılı ihtar formları.

## 3. Kredi Limitinin Belirlenmesi

### 3.1 Başvuru ve Değerlendirme Girdileri

Yeni bayi için kredi limiti, sözleşme imzasından sonra BK-01 formu ile talep edilir. Değerlendirmede üç girdi esas alınır:

1. Ciro: Bayinin son 12 aylık Demirkapan cirosu; yeni bayide iş planında taahhüt edilen yıllık alım tutarı.
2. Ödeme geçmişi: Son 24 aydaki ortalama gecikme günü, vadesinde ödenen fatura oranı ve protesto/karşılıksız çek kaydı bulunup bulunmadığı. Ödeme geçmişi verisi DKP-ERP cari hesap hareketlerinden üretilir.
3. Teminat: Bölüm 4'te tanımlanan türlerde sunulan ve kabul katsayısı uygulanmış teminat tutarı.

Bayinin KaliteNet üzerindeki iade ve uyuşmazlık kayıtları ile ServisTakip üzerindeki garanti yükümlülükleri, limit değerlendirmesinde düzeltici unsur olarak dikkate alınır.

### 3.2 Limit Hesabı

Azami kredi limiti, aşağıdaki tabloda yer alan ciro dilimine karşılık gelen üst sınırdır. Nihai limit; bu üst sınırın, ödeme geçmişi katsayısı (%100 – %70 arası) ve teminat oranı ile birlikte değerlendirilmesi sonucunda Kredi ve Tahsilat Müdürlüğünce belirlenir.

| Yıllık ciro dilimi (TL) | Azami kredi limiti (TL) | Asgari teminat oranı |
|---|---|---|
| 0 – 5.000.000 | 1.000.000 | %50 |
| 5.000.001 – 15.000.000 | 3.000.000 | %35 |
| 15.000.001 – 40.000.000 | 7.500.000 | %25 |
| 40.000.001 ve üzeri | 15.000.000 | %25 |

Asgari teminat oranı, ilk 12 ayını doldurmamış bayilerde 10 puan yükseltilerek uygulanır. Bir Risk Grubundaki bayilerin toplam limiti, grubun birleşik cirosuna karşılık gelen azami limitin %120'sini geçemez.

### 3.3 Yeni Bayi Limiti

İlk 12 ayını doldurmamış bayilere, ciro dilimi ne olursa olsun en fazla 750.000 TL limit tanımlanır. Bu bayilerde ilk üç sevkiyat, peşin ödeme veya %100 teminat karşılığında yapılır.

## 4. Kabul Edilen Teminat Türleri

### 4.1 Türler ve Kabul Katsayıları

| Teminat türü | Kabul katsayısı | Geçerlilik koşulu |
|---|---|---|
| Nakit bloke mevduat (TL) | %100 | Şirket hesabında bloke talimatı |
| Döviz bloke mevduat | %95 | Bloke talimatı ve kur dönüşümü |
| Banka teminat mektubu | %100 | Süresiz veya en az 12 ay vadeli, şartsız |
| Taşınmaz ipoteği | %80 | Birinci derece, ekspertiz raporlu |
| Kefalet senedi (gerçek kişi) | %60 | Mal bildirimi ile birlikte |
| Ticari çek/senet | %50 | Son 24 ayda karşılıksız kaydı olmayan |

Nakit ve döviz bloke mevduat dışındaki teminatların toplamı, kredi limitinin %70'ini aşamaz. Teminatların kabulü, BK-02 formu ve ekleriyle Kredi ve Tahsilat Müdürlüğünce onaylanır.

### 4.2 Teminatın İzlenmesi

Teminat geçerlilik süreleri DKP-ERP üzerinde takip edilir. Süresi 60 gün içinde dolacak teminatlar için bayiye DemirBayi portalı üzerinden yenileme bildirimi gönderilir. Süresi dolan teminat, limit hesabından düşülür; limitin teminatsız kalması hâlinde Bölüm 7 uygulanır.

## 5. Vade ve Ödeme Koşulları

### 5.1 Standart Vade

Standart vade, fatura düzenlenme tarihinden itibaren 45 gündür. Vade, fatura üzerinde ve DemirBayi portalında açıkça gösterilir. Standart vadeden farklı vade talepleri, «Bayi Satış ve İskonto Politikası» kapsamında değerlendirilir.

### 5.2 Vade Hesabı ve Ödeme

Vade hesabında fatura tarihi esas alınır; ayın son günü düzenlenen faturalarda vade, takip eden ayın son gününden itibaren işletilir. Ödeme, şirket banka hesaplarına yapılan transferle veya DemirBayi portalında tanımlı ödeme yöntemleriyle gerçekleştirilir. Tahsilat kaydı, değer tarihi esas alınarak DKP-ERP'ye işlenir.

## 6. Vadesi Geçen Alacaklarda İşlem Basamakları

Vadesi geçen alacaklar, gecikme günü sayısına göre aşağıdaki basamaklarla yönetilir. Tüm adımlar DKP-ERP üzerinde zaman damgasıyla kayıt altına alınır.

| Gecikme günü | İşlem | Sorumlu birim |
|---|---|---|
| 1 | Otomatik bilgilendirme e-postası (kredi@demirkapan.example) | Sistem / Kredi ve Tahsilat |
| 3 | Telefonla teyit ve ödeme planı görüşmesi | Kredi ve Tahsilat Uzmanı |
| 7 | Yazılı ihtar (BK-05) ve bayi portalı bildirimi | Kredi ve Tahsilat Müdürlüğü |
| 10 | Sevkiyatın durdurulması, limitin bloke edilmesi | Kredi ve Tahsilat Müdürlüğü |
| 30 | Yeni sipariş kabulünün kapatılması, teminatların nakde çevrilmesinin değerlendirilmesi | Kredi ve Tahsilat Müdürlüğü |
| 45 | Dosyanın yasal takip için Hukuk Müşavirliğine devri | Kredi ve Tahsilat Müdürlüğü |

Gecikme 10 günü aştığında bayi, ödeme yapmadan veya teminatı güçlendirmeden yeni sipariş veremez. Kısmi ödeme alınması, durdurma kararını kendiliğinden kaldırmaz; durdurmanın kaldırılması için Bölüm 8'deki yetkili onayı gerekir.

## 7. Sevkiyatın Durdurulması

Sevkiyat, aşağıdaki durumlardan herhangi birinde otomatik olarak durdurulur:

- Gecikme günü sayısının 10'a ulaşması,
- Kredi limitinin aşılması ve limit aşımı onayının alınmamış olması,
- Teminatın süresinin dolması ve 30 gün içinde yenilenmemesi,
- Bayinin Risk Grubunda yer alan bir bayide 30 günü aşan gecikme bulunması.

Durdurma kararı DKP-ERP üzerinde sevkiyat blokajı olarak tanımlanır ve DemirBayi portalında bayiye gerekçesiyle gösterilir. Sevkiyat, blokaj kaldırılmadan hiçbir koşulda başlatılamaz. Blokajın kaldırılması, gecikmenin kapatılması veya Bölüm 8'de belirtilen yetkili onayı ile mümkündür.

## 8. Limit Aşımı ve Blokaj Kaldırma Onay Yetkileri

| Onay konusu | Tutar aralığı (TL) | Onay mercii |
|---|---|---|
| Limit aşımı | 0 – 250.000 | Kredi ve Tahsilat Müdürü |
| Limit aşımı | 250.001 – 1.000.000 | Finans Direktörü |
| Limit aşımı | 1.000.001 – 3.000.000 | Mali İşler Genel Müdür Yardımcısı |
| Limit aşımı | 3.000.001 ve üzeri | İcra Kurulu |
| Sevkiyat blokajının kaldırılması | 0 – 500.000 | Finans Direktörü |
| Sevkiyat blokajının kaldırılması | 500.001 ve üzeri | Mali İşler Genel Müdür Yardımcısı |

Limit aşımı onayları BK-04 formu ile alınır ve en fazla 30 gün geçerlidir; bu süre sonunda aşım kendiliğinden kapanır. Aynı bayi için 12 ay içinde üçüncü kez limit aşımı onayı talep edilmesi hâlinde, limitin kalıcı olarak revize edilmesi Bölüm 9 kapsamında değerlendirilir.

## 9. Limitlerin Gözden Geçirilmesi

Kredi limitleri, her yıl Ocak ve Temmuz aylarında olmak üzere altı ayda bir gözden geçirilir. Gecikme günü ortalaması 10 günün üzerinde olan veya Risk Grubunda yer alan bayiler üç ayda bir değerlendirmeye alınır. Bayinin talebi üzerine yapılan limit artırım başvuruları BK-03 formu ile yürütülür ve değerlendirme süresi başvuru tarihinden itibaren 10 iş günüdür.

Gözden geçirme sonuçları, gerekçeleriyle birlikte Kredi ve Tahsilat Müdürlüğünce kayıt altına alınır ve Finans Direktörüne aylık rapor olarak sunulur.

## 10. Kayıt, Raporlama ve Sistem

Limit, teminat, vade ve tahsilat verileri DKP-ERP üzerinde tek kaynak olarak tutulur; DemirBayi portalı bu veriyi salt okunur biçimde gösterir. Kredi ve Tahsilat Müdürlüğü her ayın 5. iş gününe kadar; toplam alacak bakiyesi, vadesi geçen alacak yaşlandırması, bloke bayi sayısı ve limit aşımı onaylarını içeren raporu Finans Direktörüne sunar. Kayıtlar, ilgili mevzuat ve şirket saklama esaslarına uygun olarak muhafaza edilir.

## 11. Yürürlük ve İlgili Belgeler

Bu politika 01.01.2026 tarihinde yürürlüğe girer ve yürürlükten kaldırdığı önceki sürümün yerine geçer. İskonto, ödeme koşulları ve vadeli satış esasları için «Bayi Satış ve İskonto Politikası» ile birlikte uygulanır. Aksine bir hüküm bulunmayan hâllerde ilgili mevzuat esas alınır.

## Sürüm Geçmişi

| Sürüm | Tarih | Değişiklik özeti |
|---|---|---|
| 1.0 | 15.03.2021 | Politikanın ilk yayımı |
| 1.1 | 10.01.2022 | Teminat türleri ve kabul katsayıları eklendi |
| 1.2 | 01.08.2023 | Risk Grubu tanımı ve birleşik limit kuralı eklendi |
| 1.3 | 01.04.2024 | Limit aşımı onay yetkileri kademelendirildi |
| 1.4 | 01.01.2025 | Vade ve sevkiyat durdurma eşikleri revize edildi; gözden geçirme takvimi ve raporlama yükümlülüğü güncellendi |
| 2.0 | 01.01.2026 | Standart vade süresi kısaltıldı; sevkiyat durdurma gecikme eşiği düşürüldü |
