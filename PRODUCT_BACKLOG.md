# Product Backlog — ise-infrastructure-demo

**Durum:** Gereksinim bağlantılı iş envanteri · **Tarih:** 24 Aralık 2026 (Europe/Istanbul)

**Kaynak baseline:** [bc5f76e991b2](https://github.com/cigdemavci/ise-infrastructure-demo/tree/bc5f76e991b25d2a024134e63d57cfd2cf73f250) · **Kapanan işler:** [COMPLETED_WORK.md](COMPLETED_WORK.md)

GitHub issue/PR durumları bu derleme anındaki kayıttır. 0 açık issue, 1 açık PR; 0 kapalı issue, 0 birleştirilmiş ve 0 birleştirilmeden kapatılmış PR tarandı. `state=all`, `per_page=100` koleksiyonları son sayfaya kadar incelendi. Bir issue ve onu gerçekleştiren PR farklı izleme nesneleridir; satır sayıları bağımsız ürün özelliği sayısı değildir.

Kaynak önceliği ve atamalar kaynak kayıttan alınır; belirtilmeyenler atanmış/onaylanmış sayılmaz. Plan önceliği, efor, Major/Minor, kritiklik ve sıra bu güncellemede mevcut kapsama dayanarak atanmış ilk planlama değerleridir. Açık PR'lar inceleme işidir; ürünün teslim edildiğini göstermez. Bu belgeler canlı GitHub durumunun yerine geçen onay kaydı değildir.

## Efor, öncelik ve kritiklik ölçeği

**Planlama güncellemesi:** 24 Aralık 2026. Aşağıdaki değerler mevcut iş/kabul kapsamından çıkarılan ilk mühendislik tahminleridir; ölçülmüş süre, gerçekleşmiş efor veya teslim tarihi taahhüdü değildir. Kullanıcının bu güncelleme talebi doğrultusunda planlama alanlarına atanmıştır; kaynak issue önceliği, atanan kişi, gereksinim onayı ve iş durumu ayrı tutulur.

| Alan | Ölçek / yorum |
| --- | --- |
| Kalan efor (kişi-gün) | 1 kişi-gün = 8 saat etkin çalışma. Aralık; analiz, uygulama veya belge üretimi, ilgili testler ve bir inceleme/düzeltme turunu kapsar. Onay bekleme, donanım kuyruğu ve gözetimsiz deney çalışma süresi hariçtir. Araştırma belirsizliğinde aralık geniş tutulur; ilk teknik inceleme/deney sonrası güncellenir. |
| Plan önceliği | P0: güvenli kullanım, gönderim veya mevcut teslimi engelleyen iş; P1: sonraki çalışma diliminde ele alınacak ana gereksinim veya bağımlılık; P2: planlı normal geliştirme/doğrulama; P3: mevcut teslimin dışında isteğe bağlı iyileştirme. |
| Major / Minor | Major: temel davranış, mimari, arayüz/veri sözleşmesi, deney tasarımı veya ana bilimsel iddiayı değiştiren/genişleten iş. Minor: bu sözleşme ve iddiaları değiştirmeyen yerel düzeltme, belge veya bakım işi. Bu alan sürüm numarası veya hata şiddeti değildir. Küçük eforlu bir iş Major olabilir. |
| Kritiklik | Kritik: güvenli kullanım, veri bütünlüğü veya ana bilimsel sonucun geçerliliği için engelleyici risk. Yüksek: ana işlevi, güvenilirliği veya kabul kanıtını önemli ölçüde etkiler. Orta: etkisi sınırlı, yönetilebilir bağımlılık ya da kalite riski. Düşük: ağırlıkla sunum, bakım veya kolaylık etkisi. |
| Sıra ve gerekçe | Proje içi önerilen ele alma sırası; bağımlılık, teslim değeri ve risk gerekçesiyle birlikte verilir. Önkoşul niteliğindeki P1/P2 iş, bağımlı P0 işin tamamlanmasından önce başlayabilir. |

Kaynak önceliği bulunan kayıtlarda bu değer korunur; **Plan önceliği** bu güncellemenin planlama kararıdır. Kritiklik ile öncelik birbirinin otomatik karşılığı değildir. Açık PR satırlarının eforu kalan inceleme/uyarlama işidir; ilişkili issue'nun toplam kapsamına dahildir ve proje toplamına ikinci kez eklenmemelidir. Tamamlanan kayıtların gerçekleşmiş eforu geriye dönük uydurulmaz; açık iş durumları bu tahmin güncellemesiyle değiştirilmez.

## Açık işler

| İş | Durum | Kaynak önceliği | Atanan | Gereksinim / kaynak ihtiyaç | Kabul veya sonraki kanıt | Kalan efor (kişi-gün) | Plan önceliği | Major / Minor | Kritiklik | Sıra ve gerekçe |
|---|---|---|---|---|---|---|---|---|---|---|
| [PR #1 — docs: project-specific process tailoring](https://github.com/cigdemavci/ise-infrastructure-demo/pull/1) | TASLAK PR | Belirtilmemiş | Atanmamış | [BREQ-P001 (taslak)](PRODUCT_BACKLOG.md#breq-p001) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 0.25–0.5 | P2 | Minor | Düşük | 01 — Küçük yayın/demonstrasyon kapsamı için seçilen süreçleri, koşullu kapıları ve kanıt bağlantılarını tek belge inceleme turunda doğrula; yeni altyapı geliştirmesi yok. |

## Efor sayımı ve bağımlılık notları

Sıra sütunu proje içi önerilen ele alma sırasıdır; mevcut iş tablosunun kaynak sırası korunmuştur. Hazırlık işleri paralel ilerleyebilir; bağlı işlerin kabulü önkoşulları sağlanmadan tamamlanmış sayılmaz.

- Tek açık PR için yalnız kalan belge inceleme/uyarlama emeği tahmin edilmiştir; yeni uygulama, süreç kabulü veya ürün teslimi olarak sayılmaz.

Kapsam örtüşmeleri ve dış proje bağımlılıkları nedeniyle satırlar körlemesine toplanarak tek bir portföy teslim süresi çıkarılmaz.

## Değişiklik kaydı

| Tarih | Değişiklik | Dayanak / sınır |
| --- | --- | --- |
| 24 Aralık 2026 | 1 açık işe kalan efor aralığı, plan önceliği, Major/Minor, kritiklik ve gerekçeli sıra eklendi; Öncelik sütunu Kaynak önceliği olarak adlandırıldı. | Kullanıcının planlama güncellemesi talebi ve mevcut iş/kabul kapsamı. Kaynak kimlik, durum, atama, bağlantı ve gereksinim/kabul metinleri korundu; gereksinim veya merge onayı verilmedi. |

## Kaynak ve güncelleme kuralı

- İşlerin kanonik durumu GitHub issue/PR kayıtlarıdır. Yeni iş, durum değişikliği veya merge sonrasında ilgili satır ve gereksinim bağlantısı aynı dokümantasyon değişikliğinde güncellenmelidir.
- Kapanış kaydına issue sonucu, birleşen PR/commit, tarih ve kabul/kanıt bağlantısı birlikte yazılır. `not_planned`, duplicate veya birleştirilmeden kapatma, tamamlanmış ürün teslimi olarak sayılmaz.
- Kod veya eski test çıktısının bulunması tek başına gereksinim kabulü sayılmaz. Bu görevde üretim kodu/test değişikliği veya yeni test çalıştırması yapılmadı.
- [Proje kapsamı / README.md](https://github.com/cigdemavci/ise-infrastructure-demo/blob/bc5f76e991b25d2a024134e63d57cfd2cf73f250/README.md)

## Taslak gereksinim eşleme kaydı

Aşağıdaki `BREQ-*` kimlikleri bu belge için oluşturulan **izleme adaylarıdır**; mevcut veya insan tarafından onaylanmış SRS kimliği değildir. Her aday kaynak işin ifade ettiği ihtiyacı gösterir. İlgili ölçülebilir SRS/kabul kriteri onaylandığında bu bağlantı onunla değiştirilmelidir. Bir adayın kapalı PR ile ilişkisi gereksinimin kabul edildiği anlamına gelmez.

### BREQ-P001

- **İhtiyaç:** Projenin kapsam ve olgunluğuna uygun süreç seçimi, koşullu uygulama, evre kapıları ve inceleme düzeni belgelenmeli; seçilen süreç ile uygulanmış kanıt ayrı gösterilmelidir.
- **Kaynak:** [PR #1](https://github.com/cigdemavci/ise-infrastructure-demo/pull/1)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli.

<!-- task-board-plan-20261224:start -->
## Görev panosu ve proje planı

[TASK_BOARD.md](TASK_BOARD.md) günlük durum ve issue bağlantılarını; [PROJECT_PLAN.md](PROJECT_PLAN.md) kapsam, kilometre taşları, bağımlılıklar ve kabul kanıtını gösterir.

### Issue eşleme güncellemesi — 24 Aralık 2026

| Kaynak iş | Takip issue | Gereksinim |
| --- | --- | --- |
| PLAN-VERIFY-01 | [#3](https://github.com/cigdemavci/ise-infrastructure-demo/issues/3) | [PLAN-VERIFY-01](PROJECT_PLAN.md#plan-verify-01) |

Bu bağlantı güncellemesi kaynak satırları kapatmaz veya kaynak tahminleri değiştirmez. Aynı iş kapsamındaki birden çok satır tek issue altında tutulabilir.
<!-- task-board-plan-20261224:end -->
