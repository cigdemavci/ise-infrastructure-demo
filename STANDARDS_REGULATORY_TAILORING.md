# Standards & Regulatory Tailoring — ise-infrastructure-demo

**Baseline:** v0.1 · 2026-12-24 · **Durum:** önerilen araştırma tailoring'i, PI/PA incelemesi bekliyor.

**Kapsam:** Explainable architecture, quantum reliability ve gossip kavramlarının örnek göstergelerle anlatıldığı statik demo.

## 1. Uygulanabilirlik kararı

Yayınlanmış demo ölçümleri gerçek deney/production parametresi değildir.

Bu belge sertifikasyon/uygunluk beyanı, hukuki görüş veya test sonucu değildir. Standartlar sözleşme veya mevzuatla zorunlu kılınmadıkça mühendislik referansıdır. Yasal yükümlülükler tailoring kararıyla kaldırılamaz; yürürlük, ülke, veri, intended purpose ve rol bazında yetkili inceleme gerekir.

- **A:** seçilen araştırma/tasarım hedefi; kanıt doğrulanmadı.
- **T:** seçili süreç/kontrol ile sınırlı; tam standart uygunluğu aranmaz.
- **K:** kapsam tetiklenince değerlendirme/uygulama; bu iterasyonda açık.
- **N:** mevcut kapsamda uygulanmaz, kapsam değişirse yeniden değerlendir.

## 2. Tailored standards applicability matrix

| ID | Referans | Karar | Projeye özgü uygulama / gerekçe | Beklenen doğrulama kanıtı |
|---|---|---|---|---|
| ST-ISEINFRASTRU-01 | [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) | A — hedef | Simülasyon grafiklerini renk tekeline bırakma; klavye erişimi. | Contrast, keyboard ve alternative labels |
| ST-ISEINFRASTRU-02 | [ISO/IEC 25010:2023](https://www.iso.org/standard/25010) | A — hedef | Simüle göstergelerin research measurement diye sunulmamasını denetle. | Scenario walkthrough / visible disclaimer |
| ST-ISEINFRASTRU-03 | [OWASP ASVS](https://owasp.org/projects/ASVS) | T — seçili | Harici bağımlılık, veri alımı ve browser input yüzeyini gözden geçir. | Network ve input kontrolü |
| ST-ISEINFRASTRU-04 | [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html) | T — seçili | Araştırma/rehber/demo için tanımlama, sürüm, review ve V&V; üretim işletme süreçleri yok. | Baseline, review ve değişiklik kaydı |
| ST-ISEINFRASTRU-05 | [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) | T — seçili | Araştırma/işlev amaçlarını ölçülebilir kabul kriterine dönüştür; üretim şartnamesi iddiası yok. | Kapsam, RQ veya acceptance criteria |
| ST-ISEINFRASTRU-06 | [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | T — seçili | Uygunsa boundary, concern, interface ve view; belge kataloğunda deployment zorunlu değil. | Boundary/ADR veya şema |

## 3. Regulatory applicability register

| ID | Düzenleme | Durum ve tetikleyici | Gerekli değerlendirme / kanıt |
|---|---|---|---|
| REG-ISEINFRASTRU-01 | [TR 6698 KVKK](https://www.kvkk.gov.tr/Icerik/6649/Personal-Data-Protection-Law) | K — Türkiye'de kişisel veri işlenirse (depo/CI logları ve kullanıcı verileri dahil). | Veri envanteri, amaç/hukuki sebep, minimizasyon, erişim, imha ve aktarım değerlendirmesi. |
| REG-ISEINFRASTRU-02 | [AB GDPR (2016/679)](https://eur-lex.europa.eu/eli/reg/2016/679) | K — AB kapsam koşulları sağlanıp kişisel veri işlenirse; araştırma tek başına muafiyet değildir. | Art. 3 kapsam, controller/processor, hukuki dayanak, gerekiyorsa DPIA ve transfer kararı. |

AI bileşeni eklenirse AI Act kapsamı ve kullanım amacı ayrıca değerlendirilir. Sektör, ülke, sözleşme ve dağıtım değiştiğinde lisans/IP, veri kullanım sözleşmesi, etik kurul, bilgi güvenliği ve gerektiğinde ürün/kurum mevzuatı ayrıca taranır.

## 4. Traceability ve doğrulama

**Mevcut depo referansları (başlangıç noktaları, doğrulanmış uygunluk kanıtı değildir):**

- [README.md](README.md)

Uygulama/test kanıtı yoksa tasarım incelemesi ve test planı hazırlanır; gate kapatılmaz.

Her ST/REG ID için takip: **ID → requirement/quality constraint → ADR/ICD veya process → test/review ID → immutable evidence/CI run → karar**. Mevcut requirement/test ID'si henüz eşlenmemişse OPEN olarak kalır; uydurma eşleme yapılmaz. Matris satırları backlog kabul kriterlerine dönüştürülebilir; değişiklik kontrolüyle güncellenir.

## 5. Review ve gate

| Kapı | Sorumlu rol | Çıkış koşulu |
|---|---|---|
| G0 — applicability | PI / Project Lead; gerektiğinde hukuk/etik | Scope, jurisdiction, data class, intended purpose, A/T/K/N gerekçeleri onaylı |
| G1 — design | Architecture/Engineering Lead + PA | ST/REG→requirements/quality constraints ve ADR/ICD; risk kontrolleri ve test yöntemi |
| G2 — verification | V&V / bağımsız reviewer | Test/inceleme kanıtı, negatif/regression senaryoları; eksik/başarısız kanıt için nonconformance, owner ve düzeltme |
| G3 — release/pilot | PI + PA + yetkili kurum/domain/hukuk gerektiğinde | Koşullu REG tetikleyicileri tekrar incelendi; geçerli sürüm ve gerçek veri/dağıtım izinleri doğrulandı |

Repo CI kullanılıyorsa değişiklikler PR ve zorunlu test/approval gate'leriyle alınır. Regulatory değerlendirme tamamlanmadan ilgili gerçek kişisel/hassas veri, saha/klinik/operasyonel pilot veya piyasaya sunum yapılmaz. Satır kapatılmadan resmi standardın geçerli edisyonu, uygulanacak maddesi ve kanıtı tam metin üzerinden doğrulanır. Resmi açık katalog/rehber/kanunlar kaynak alınmıştır; lisanslı standartların tam madde metinleri incelenmemiştir.

**Change trigger:** yeni mimari/ICD, AI model veya veri seti, cloud/dağıtık dağıtım, yeni ülke, kullanıcı grubu, amaç, dış tedarikçi, regülasyon/edisyon değişimi veya pilot. Tailoring kararı configuration management kapsamında sürümlenir.
