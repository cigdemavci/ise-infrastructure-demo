# PROJECT PLAN — ise-infrastructure-demo

**Belge:** PP-001 / v0.1 · **Tarih:** 2026-12-24 · **Durum:** Öneri / proje sorumlusu onayı bekliyor  
**İnceleme baseline:** `b45a3b53ac9ba5fe21d1f153c56b7822899dbd00` (review branch; merge/approval anlamına gelmez)  
**Yaşam döngüsü profili:** demo

## 1. Amaç ve kapsam

Public illustration of explainable architecture, quantum reliability and gossip.

Odak: Synthetic demonstrations, browser interaction and safe public presentation.

Başarı ölçütü: Verify visual scenarios and smoke; no actual benchmark or production claims.

Mevcut kapsam korunur. Yeni araştırma sorusu, gerçek veri, üretim dağıtımı veya fon/ekip taahhüdü ayrı onay olmadan bu planın parçası değildir.

## 2. Planın kaynakları ve yönetişim

- [README.md](README.md)
- [PROCESS_TAILORING.md](PROCESS_TAILORING.md)
- [docs/process/PROCESS_IMPLEMENTATION.md](docs/process/PROCESS_IMPLEMENTATION.md)
- [GitHub açık işler ve canlı durum](https://github.com/cigdemavci/ise-infrastructure-demo/issues?q=is%3Aissue+is%3Aopen)
- [Mevcut tailoring ve süreç kontrolü inceleme PR'ı](https://github.com/cigdemavci/ise-infrastructure-demo/pull/1)

Bu belge mevcut teknik/alt proje planlarının yerine geçmez; onları proje düzeyinde WBS, bağımlılık, risk ve kabul ile bağlar. W1, W2 vb. proje sorumlusu tarafından onaylanan başlangıca göre teklif edilen sıra ve göreli çalışma haftalarıdır; tarih, kapasite ve bütçe belirlenmedi.

## 3. WBS ve kilometre taşları

| Work package | Çıktı / iş | Hedef faz | Öncelik (öneri) | Issue bağlantıları | Kabul / exit gate |
|---|---|---|---|---|---|
| WP-01 | Demo baseline | W1 | P0 | Planlanmış iş; issue henüz doğrulanmadı | Architecture, quantum, gossip semantik ve sentetik veri kontrolü. |
| WP-02 | Tarayıcı doğrulama | W2 | P1 | Planlanmış iş; issue henüz doğrulanmadı | Kriz, noise, recovery ve bağlantı/interaction smoke. |
| WP-03 | Yayın review | W3 | P1 | Planlanmış iş; issue henüz doğrulanmadı | Bir çalışma koşumu temsili; gerçek benchmark iddiası yok. |

**Kritik yol:** WP-01 → WP-02 → WP-03. Bu sıra plan önerisidir; paralel iş/iş bağımlılıkları ilgili issue ve mevcut planla teyit edilir. CI/SCM, risk ve dokümantasyon her fazda yürür; blokaj kapatılmadan sonraki faz kabul edilmez.

## 4. İş izlenebilirliği ve sorumluluklar

24 Aralık 2026 GitHub arama anlık görüntüsü: 0 açık issue. Atama bilgisi canlı issue'dan alınmıştır; bu belge kişi ataması yapmaz. Açık issue ataması doğrulanmadı; proje sorumlusu rolü ve kapasitesi teyide tabidir.

| WBS | Açık iş | Mevcut assignee | Durum |
|---|---|---|---|
| — | Açık issue bulunmadı; WBS henüz issue'lara ayrılmadı | — | Plan önerisi |

- Proje yürütücüsü: kapsam, kaynak, risk, milestone ve kabul kararlarını onaylar.
- İş sahibi: issue kriterini, tahmini eforu, branch/PR ve teslim kanıtını günceller; mevcut GitHub ataması esas alınır.
- Bağımsız reviewer: risk seviyesine uygun değerlendirme yapar; yazarın kendi onayı yeterli değildir.
- GitHub issue, PR ve commit referansları değişiklik/SPR/kanıt kaydıdır; issue kapanışı tamamlanma iddiası değildir, kabul kanıtı gerekir.

## 5. Kaynak, risk, varsayım ve bağımlılık

Kapasite, bütçe, kesin bitiş ve yeni personel ataması: mevcut onaylı kaynak varsa o geçerli; bu planla yeni taahhüt verilmez. İlk review'da efor/availability teyidi ve kaynak çakışmaları kontrol edilir.

| Risk/bağımlılık | Aksiyon | Owner (rol) |
|---|---|---|
| Temsili göstergenin gerçek deney/veri gibi algılanması; açık disclaimer ve browser doğrulaması. | İlgili WBS çıkış kriterini kanıtla, açık SPR/issue kapanana kadar kabul verme. | Proje sorumlusu / bağımsız doğrulayıcı |
| Eksik veya eskimiş kaynak/kanıt | Yalnız yetkili kaynak, revision ve eksik kayıt; sonuç uydurma yok. | İş sahibi |
| CI/merge kontrolü ve insan onayı | Mevcut workflow başarısı ile native required check enforcement ayrı doğrulanır; risk kapısı geçilmeden merge yok. | Repo yöneticisi / reviewer |
| Kaynak ve takvim belirsizliği | İlk plan review'da tarihler, bağımlılık ve efor onaylanır; sapma RAID kaydına girer. | Proje yürütücüsü |

## 6. İzleme, kontrol ve kapanış

- Haftalık kontrol: issue durumları, milestone sapması, block/RAID, test ve bağımsız review sonucu. Kritik risk veya scope değişiminde yeniden planla.
- Ölçüm: planlanan/kabul edilen iş paketi sayısı, açık SPR, risk yaşlandırması, requirement→test→evidence bağları ve mevcut aşamaya uygun CI koşumları. Açık iş sayısından tamamlanma yüzdesi türetilmez.
- Çıkış: ilgili kabul kriterleri, exact SHA/rapor ve onay kaydı; eksik veya doğrulanmamış işler açık kalır. Araştırma teslimi, yayın veya dağıtım ayrı karardır.
- Sonraki review: WP-01 / Demo baseline; proje sahibi başlangıç ve kapasiteyi teyit eder.

**Onay:** bekliyor. Belge değişiklikleri PR ile; milestone/issue tarihleri ve atamaları canlı sistemde yetkili kişi tarafından güncellenir.

## Organizasyon ve rol dağılımı

[ORGANIZATION.md](ORGANIZATION.md) — proje organizasyon şeması, mevcut atamalar, ortak fonksiyonlar, RACI ve bağımsız onay sınırları. Görev ve rol onayı canlı kayıtlarda ayrı yürütülür.
