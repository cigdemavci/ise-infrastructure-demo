# Intelligent Software Engineering Infrastructure kalite modeli

- **Belge durumu:** Kalite modeli adayı; ürün kabulü veya kapı onayı değildir.
- **Değerlendirme durumu:** `NOT_EVALUATED` — aşağıdaki tüm kısıtlar; bu belge değişikliği çalıştırma kanıtı içermez.
- **İncelenen kaynak:** [cigdemavci/ise-infrastructure-demo@86e53a5ea34f](https://github.com/cigdemavci/ise-infrastructure-demo/tree/86e53a5ea34f3c47299d65b2e28397bd2ce142b7) (`main`)
- **Kaynak commit / tree:** `86e53a5ea34f3c47299d65b2e28397bd2ce142b7` / `9288cacca33ed4e2c6a3eb2c476445920d649e44`
- **Hazırlandı:** 2026-12-24
- **Gezinme:** [README](../../README.md)

## Amaç ve mevcut olgunluk

Explainable Architecture, Quantum Reliability ve Gossip Protocol panellerinin temsili etkileşimleri, gösterge bütünlüğü ve tarayıcı kullanılabilirliği.

Ana dal bağımsız bir HTML/JavaScript gösterimidir; otomatik test paketi veya gerçek mimari/kuantum/ağ ölçüm altyapısı değildir. Göstergeler simülasyon için üretilir; araştırma sonucu veya üretim parametresi olarak sunulmaz.

## Kaynak önceliği ve ilgili çalışmalar

[README](../../README.md) ve [index.html](../../index.html) kapsamın tek ürün kaynaklarıdır. Üç panel, TR/EN dil seçimi, tema, senaryo ve otomatik gösterim kontrolleri değerlendirme kapsamındadır.

Güncel ana dalda incelenen açık PR'lar: [PR #4 — docs: tailor applicable standards and regulations](https://github.com/cigdemavci/ise-infrastructure-demo/pull/4); [PR #1 — docs: project-specific process tailoring](https://github.com/cigdemavci/ise-infrastructure-demo/pull/1). Bu dallardaki uygulama, eşik veya test beyanları ana dalın kabul kanıtı değildir. İş listesi/pano/plan artık ana daldadır; BREQ-* önerileri taslak/onaysız statüsünü korur.

## Kalite modelinin uyarlanması ve yorum

Bu özgün proje uyarlaması [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) ürün kalite modeli ve [ISO/IEC 25023:2016](https://www.iso.org/standard/35747.html) ölçüm bağlamının kamuya açık açıklamalarından esinlenir. Standart metni kopyalanmaz ve uygunluk iddiası kurulmaz. Seçilen nitelikler projenin ilgili kaygılarını kapsar; standardın tümünü uygulama iddiası taşımaz. Eşikler depo kaynağına veya açıkça önerilmiş protokole dayanır; ISO'ya atfedilen hayalî sayılar değildir.

Eşik kökeni ile sonuç ayrı alanlardır: **existing**, kaynakta bulunan koşulu ve varsa özgün taslak statüsünü korur; **proposed**, normal proje incelemesine sunulan yeni ölçülebilir hedeftir; **calibration-required**, kabul hükmünden önce iş yükü/eşik/referans için gerekçeli protokol gerektiğini belirtir. Test dosyasına bağlantı çalıştırılabilir doğrulama kodunun varlığını gösterir, başarılı sonuç değildir. **PLANNED**, sonucu sunulmamış doğrulamayı açıkça işaretler.

## Kalite nitelikleri

| ID | Nitelik | Kritiklik | Proje gerekçesi |
| --- | --- | --- | --- |
| <a id="ised-qa-01"></a>ISED-QA-01 | Temsili içerik ve kapsam dürüstlüğü | Kritik | Simüle edilmiş mimari/kuantum metrikleri gerçek sistem güvenilirliği gibi algılanmamalıdır. |
| <a id="ised-qa-02"></a>ISED-QA-02 | Sayısal ve durum bütünlüğü | Yüksek | Senaryo/öncelik değişimleri geçersiz sayılar veya çelişkili açıklamalar üretmemelidir. |
| <a id="ised-qa-03"></a>ISED-QA-03 | Erişilebilirlik ve kontrol edilebilir hareket | Yüksek | Canvas ve animasyonun temel bilgisi klavye ve metinle de erişilebilir olmalıdır. |
| <a id="ised-qa-04"></a>ISED-QA-04 | Dil, tema ve hata tutarlılığı | Yüksek | TR/EN ve tema geçişleri karar anlamını, kontrol etiketini veya seçili durumu kaybetmemelidir. |
| <a id="ised-qa-05"></a>ISED-QA-05 | Taşınabilirlik ve bakım | Orta | Tek dosyalı gösterim çevrimdışı kullanılabilirlik, tarayıcı davranışı ve kaynak tüketimi bakımından ölçülebilmelidir. |

## Ölçülebilir kalite kısıtları

### ISED-QC-01

- **Nitelikler ve iz:** [ISED-QA-01](#ised-qa-01). [README](../../README.md), [index.html](../../index.html)
- **Metrik, birim ve kapsam:** Temsili kapsam açıklaması olan panel sayısı; gerçek kişisel/araştırma verisi veya gerçek hizmet onayı iddiası sayısı.
- **Kabul koşulu:** 3/3 panelin ortak veya yerel açıklaması simülasyon olduğunu belirtir; gerçek veri ve gerçek hizmet onayı iddiası 0.
- **Eşik kökeni:** existing — simülasyon sınırı; görünürlük ölçütü proposed.
- **Doğrulama ve kanıt:** PLANNED: ilk görünüm, her panel ve her dilde içerik incelemesi. Sayısal göstergeler gerçek ölçüm sonucu diye aktarılmaz.
- **Sorumlu roller:** İçerik sahibi; bağımsız inceleyici.
- **Mevcut sonuç:** `NOT_EVALUATED`.

### ISED-QC-02

- **Nitelikler ve iz:** [ISED-QA-02](#ised-qa-02). [index.html](../../index.html): computeGossipStats / stepQuantumReliability / evaluateExplainableArchitecture
- **Metrik, birim ve kapsam:** Yerleşik senaryo ve kontrol sınırlarında NaN/Inf, tanım dışı oran ve yanlış gerekçe sayısı.
- **Kabul koşulu:** NaN/Inf 0; oran olarak tanımlanan değerler [0,1] (yüzde gösteriminde [0,100]) içinde; gösterilen açıklama seçili senaryo/öncelikle eşleşir. Grafik yalnız düzgün göründüğü için doğrulanmış sayılmaz.
- **Eşik kökeni:** proposed — gösterge sözleşmesi.
- **Doğrulama ve kanıt:** PLANNED: steady/partition/decoherence/cascade senaryoları ve kontrol min/max değerleri için bağımsız beklenen durum matrisi. Otomatik test mevcut değil.
- **Sorumlu roller:** Arayüz/model geliştiricisi; test inceleyicisi.
- **Mevcut sonuç:** `NOT_EVALUATED`.

### ISED-QC-03

- **Nitelikler ve iz:** [ISED-QA-02](#ised-qa-02). [index.html](../../index.html): senaryo ve otomatik gösterim kontrolleri
- **Metrik, birim ve kapsam:** Durdurulmuş gösterimde kalan zamanlayıcı, sıfırlama sonrası taşınan önceki durum ve çift olay sayısı.
- **Kabul koşulu:** Otomatik gösterim durdurulduktan sonra bu gösterimin yeni senaryo değişimi 0; reset tanımlı başlangıca döner; tek tıklama çift ilerleme üretmez.
- **Eşik kökeni:** proposed.
- **Doğrulama ve kanıt:** PLANNED: başlat/durdur/yeniden başlat/reset/ardışık senaryo geçişi; manuel ve otomatik yollar karşılaştırılır.
- **Sorumlu roller:** Arayüz geliştiricisi.
- **Mevcut sonuç:** `NOT_EVALUATED`.

### ISED-QC-04

- **Nitelikler ve iz:** [ISED-QA-03](#ised-qa-03). [index.html](../../index.html) temel kontrol ve canvas içerikleri
- **Metrik, birim ve kapsam:** Klavye ile temel akış tamamlanma oranı (%); erişilemeyen etiket/odak/durum sayısı.
- **Kabul koşulu:** Temel kontrol akışlarının %100'ü klavyeyle tamamlanır, görünür odak ve metin etiketi bulunur; önemli bilgi yalnız renk/canvas çizgisine bırakılmaz.
- **Eşik kökeni:** proposed.
- **Doğrulama ve kanıt:** PLANNED: klavye walkthrough, erişilebilir isim/rol ve canvas çevresindeki metin özetlerinin incelemesi. Tam WCAG uygunluğu iddiası üretilmez.
- **Sorumlu roller:** Erişilebilirlik inceleyicisi; arayüz sahibi.
- **Mevcut sonuç:** `NOT_EVALUATED`.

### ISED-QC-05

- **Nitelikler ve iz:** [ISED-QA-03](#ised-qa-03). [index.html](../../index.html): animate / auto demo
- **Metrik, birim ve kapsam:** Kullanıcının durduramadığı devamlı hareket ve reduce-motion tercih ihlali sayısı.
- **Kabul koşulu:** Temel bilgiyi kapatan/rahatsız eden otomatik hareket kullanıcı tarafından durdurulabilir; reduce-motion tercihinde zorunlu olmayan hareket 0 hedeflenir. Bu davranış ölçülmeden mevcut özellik diye işaretlenmez.
- **Eşik kökeni:** proposed.
- **Doğrulama ve kanıt:** PLANNED: normal ve reduced-motion ortamında hareket kontrolü; otomatik gösterimden çıkış ve durdurma düğmesi klavye testi.
- **Sorumlu roller:** Arayüz sahibi; erişilebilirlik inceleyicisi.
- **Mevcut sonuç:** `NOT_EVALUATED`.

### ISED-QC-06

- **Nitelikler ve iz:** [ISED-QA-04](#ised-qa-04). [index.html](../../index.html): TR/EN ve tema seçimi
- **Metrik, birim ve kapsam:** Çevrilmemiş temel etiket/çelişkili seçili durum sayısı; tema/dil değişiminde sayısal durum kaybı.
- **Kabul koşulu:** TR↔EN ve açık↔koyu geçişinde temel kontrol etiketleri/uyarılar %100 doğru dilde; seçili senaryo ve değerler kaybolmaz. Metin görünürlüğü her temada incelenir.
- **Eşik kökeni:** proposed.
- **Doğrulama ve kanıt:** PLANNED: iki dil × iki tema × dört yerleşik senaryo matrisi; dil değişimi sırasında çalışan/duran durumların kontrolü.
- **Sorumlu roller:** İçerik/arayüz sahibi.
- **Mevcut sonuç:** `NOT_EVALUATED`.

### ISED-QC-07

- **Nitelikler ve iz:** [ISED-QA-05](#ised-qa-05), [ISED-QA-04](#ised-qa-04). [index.html](../../index.html), [README](../../README.md)
- **Metrik, birim ve kapsam:** Yerel dosya açılışında eksik varlık ve uncaught error sayısı; dar/geniş ekranda kırpılmış ana kontrol.
- **Kabul koşulu:** Desteklenen ortamda eksik varlık ve yakalanmamış hata 0; ana kontroller dar/geniş kayıtlı viewport'ta kullanılabilir. Kamuya yayınlanan belge kendi depo kaynaklarıyla anlaşılır olmalı.
- **Eşik kökeni:** proposed.
- **Doğrulama ve kanıt:** PLANNED: file:// veya yerel statik sunum altında ağ/konsol kontrolü, canvas yeniden boyutlandırma ve temel akış matrisi. Araştırma modeli çalıştırıldığı iddiası yok.
- **Sorumlu roller:** Bakım sorumlusu; test inceleyicisi.
- **Mevcut sonuç:** `NOT_EVALUATED`.

### ISED-QC-08

- **Nitelikler ve iz:** [ISED-QA-05](#ised-qa-05). [index.html](../../index.html): çizim ve simülasyon döngüsü
- **Metrik, birim ve kapsam:** Kontrol gecikmesi P95 (ms), frame süresi ve bellek; belirli cihaz/tarayıcı/node sayısı.
- **Kabul koşulu:** Sayısal performans bütçesi kalibrasyonla belirlenecek. Düğüm sayısı, viewport, pixel ratio, tekrar ve ölçüm sınırı dondurulmadan hız PASS'i verilmez.
- **Eşik kökeni:** calibration-required.
- **Doğrulama ve kanıt:** PLANNED: tek/üç panel, normal/otomatik gösterim ve dar/geniş ekran ölçümü; ürün sahibi hedefi pilot sonrası, kabul koşusundan önce belirler.
- **Sorumlu roller:** Performans sorumlusu; ürün sahibi.
- **Mevcut sonuç:** `NOT_EVALUATED`.

## Güncel mimari ve iş planı bağlantıları

[PRODUCT_BACKLOG.md](../../PRODUCT_BACKLOG.md), [PROJECT_PLAN.md](../../PROJECT_PLAN.md), [TASK_BOARD.md](../../TASK_BOARD.md) ve [COMPLETED_WORK.md](../../COMPLETED_WORK.md) güncel planlama kaynaklarıdır. İşin listelenmesi veya önceki belge teslimi ürünün kalite koşullarını geçtiği anlamına gelmez.

[PLAN-VERIFY-01](../../PROJECT_PLAN.md#plan-verify-01) mevcut demo/gezinti ve yayın kanıtı işini tanımlar; ISED-QC-01..07 ile ilişkilidir. İlgili kaynak issue [#3](https://github.com/cigdemavci/ise-infrastructure-demo/issues/3) inceleme/kanıt işi olarak açık kapsamda tutulur; bu belge issue'yu kapatmaz.

## Ölçüm, inceleme ve değişiklik akışı

1. Gereksinim sahibi bu görünümü kaynak baseline ve açık değişikliklerle uzlaştırır. Mevcut ID'ler, daha sıkı koşullar ve projeye özgü kapılar önceliğini korur; yeni hedef eski koşulu sessizce gevşetmez.
2. Kanıt üreticisi revizyonu, iş yükü/sentetik veri manifestini, ortamı, ölçüm sınırını ve beklenen oracle'ı dondurur. Kalibrasyon gerektiren öğe, protokol/eşik mevcut proje sürecinde incelenene kadar değerlendirilmemiş kalır.
3. Kayıt QC ID, commit SHA, run kimliği/tarihi, araç/model/konfigürasyon sürümleri, birim, örnek sayısı/payda, ölçülen değer, başarısızlıklar ve kanıt yerini içerir. Belirsizlik ve eksik önkoşul açık yazılır. Kanıt yalnız projenin izin verdiği yerde tutulur; özel veri, sır veya yasaklanmış rapor depoya eklenmez.
4. Proje sürecinin gerektirdiği bağımsız inceleyici, kaydın bu kapsamı gerçekten desteklediğini denetler. Yalnız eşleşen kanıtla PASS; gözlenen ihlalde FAIL; çözülmemiş önkoşulda BLOCKED; ölçüm yoksa NOT_EVALUATED kullanılır. Geçmiş sonuç veya ilgili PR'ın yeşil olması bu revizyonun sonucu değildir.
5. Kritik koşul yüksek ortalama kalite puanıyla telafi edilmez. Kritik ihlal mevcut proje kapısında ilgili iddiayı/kullanımı engeller; dokümanın yayımlanması operasyonel kullanımı onaylamaz.
6. Gereksinim, iş yükü, oracle, sınır veya uygulama değişikliği etkilenen QA/QC ID'lerini mevcut issue/PR'a bağlar ve kanıtı yeniler. Taslak iş listesi kaydı normal karar alınana kadar taslak kalır. Bu belge rol sorumluluğu tanımlar; kişiye iş atamaz veya yeni iş kaydı uydurmaz.

## Kalibrasyon ve açık ölçüm kararları

Ürün sahibi desteklenecek tarayıcı, donanım ve viewport matrisini belirler. Performans sorumlusu sabit senaryolarla pilot ölçüm yapar, kaynak tüketimi ve P95 dağılımını bildirir; hedefler kabul koşusundan önce dondurulur. Bu modelde testler PLANNED ve sonuçlar NOT_EVALUATED'dir.

## Ödünleşimler ve yorum sınırları

Akıcı animasyon ile düşük kaynak kullanımı ve hareket hassasiyeti birlikte değerlendirilir. Grafiklerin anlaşılır olması gerçek kuantum veya ağ modelinin doğruluğunu kanıtlamaz. Dil ve tema seçenekleri test matrisini büyütür; kritik durum/uyarılar yalnız bir dilde bırakılmaz.

## İncelenen depo kaynakları

- [README.md](../../README.md)
- [index.html](../../index.html)
- [COMPLETED_WORK.md](../../COMPLETED_WORK.md)
- [PRODUCT_BACKLOG.md](../../PRODUCT_BACKLOG.md)
- [PROJECT_PLAN.md](../../PROJECT_PLAN.md)
- [TASK_BOARD.md](../../TASK_BOARD.md)
