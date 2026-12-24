# Product Backlog — ise-infrastructure-demo

**Durum:** Gereksinim bağlantılı iş envanteri · **Tarih:** 24 Aralık 2026 (Europe/Istanbul)

**Kaynak baseline:** [bc5f76e991b2](https://github.com/cigdemavci/ise-infrastructure-demo/tree/bc5f76e991b25d2a024134e63d57cfd2cf73f250) · **Kapanan işler:** [COMPLETED_WORK.md](COMPLETED_WORK.md)

GitHub issue/PR durumları bu derleme anındaki kayıttır. 0 açık issue, 1 açık PR; 0 kapalı issue, 0 birleştirilmiş ve 0 birleştirilmeden kapatılmış PR tarandı. `state=all`, `per_page=100` koleksiyonları son sayfaya kadar incelendi. Bir issue ve onu gerçekleştiren PR farklı izleme nesneleridir; satır sayıları bağımsız ürün özelliği sayısı değildir.

Öncelikler ve atamalar kaynak kayıttan alınır; belirtilmeyenler atanmış/onaylanmış sayılmaz. Açık PR'lar inceleme işidir; ürünün teslim edildiğini göstermez. Bu belgeler canlı GitHub durumunun yerine geçen onay kaydı değildir.

## Açık işler

| İş | Durum | Öncelik | Atanan | Gereksinim / kaynak ihtiyaç | Kabul veya sonraki kanıt |
|---|---|---|---|---|---|
| [PR #1 — docs: project-specific process tailoring](https://github.com/cigdemavci/ise-infrastructure-demo/pull/1) | TASLAK PR | Belirtilmemiş | Atanmamış | [BREQ-P001 (taslak)](PRODUCT_BACKLOG.md#breq-p001) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |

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
