# Project Plan — ise-infrastructure-demo

**Sürüm:** 1.0 · **Tarih:** 24 Aralık 2026 (Europe/Istanbul) · **Durum:** yürütme ve kabul planı taslağı.

[Görev panosu](TASK_BOARD.md) · [Product backlog](PRODUCT_BACKLOG.md) · [Geçmiş kapanış kayıtları](COMPLETED_WORK.md)

## 1. Amaç ve kapsam

Explainable Architecture, Quantum Reliability ve Gossip kavramlarını küçük, yerelde açılabilen bir etkileşimli sayfada göstermek.

README’de tanımlanan üç mimari örnek ve index.html ile yerel çalışma; canlı yayın revisionının izlenebilirliği.

## 2. Mevcut temel çizgi

Kaynak: [cigdemavci/ise-infrastructure-demo @ 81bf50eadad1](https://github.com/cigdemavci/ise-infrastructure-demo/tree/81bf50eadad100f5fc0c76c1faeeaa50f40d8212). Güncel backlog ve açık issue/PR kayıtları planın dayanağıdır. Yeni bir plan dosyasının eklenmesi mevcut araştırma, test, deployment veya insan onayının tamamlandığını göstermez.

## 3. Çıktılar ve kabul

Üç mimari örnek için kabul kontrolü, yerel çalıştırma kaydı ve yayın/source revision eşlemesi.

- Her işin requirement/backlog kaydı ve takip issue’su bağlantılıdır.
- Sonuç, girdi/ortam ve commit/revision ile birlikte kaydedilir; başarısız sonuç veya eksik kanıt açık tutulur.
- Riskli politika, test kilidi veya runtime değişikliği gerekiyorsa kendi yetki ve inceleme sürecinden geçer.
- Bir iş ancak kabul ölçütü karşılanıp gerekli inceleme/kapanış kanıtı kaydedildiğinde Done olur.

### PLAN-VERIFY-01

README’deki üç etkileşimli mimari örneği ve index.html ile yerel çalıştırmayı doğrula; yayınlanan sürüm ile kaynak revisionı ilişkilendir. Temsili metrik sınırını ve canlı demo bağlantısını kontrol et. Sonuçları ortam, revision ve ekran/koşu kanıtıyla kaydet; başarısız senaryoları kusur issue’suna bağla.

Bu doğrulama işi mevcut README kapsamından türetilen yeni plan kaydıdır. İlk plan önceliği P1, etki Minor, kritiklik Orta; efor iş sahibiyle senaryo sayısı netleştirilince tahmin edilir. Takip: [#3](https://github.com/cigdemavci/ise-infrastructure-demo/issues/3).

## 4. Kilometre taşları ve bağımlılıklar

| Kapı | İş paketi | Hedef / zamanlama | Önkoşul | Takip | Çıkış kanıtı |
| --- | --- | --- | --- | --- | --- |
| M1 | Demo ve süreç kapsamını sabitle | İlk inceleme dilimi; takvim TBD | README ve güncel demo revisionı | [#1](https://github.com/cigdemavci/ise-infrastructure-demo/pull/1) | Gösterilen davranış ve temsili sonuç sınırları açık |
| M2 | Kabul senaryolarını yürüt | M1 sonrası | Senaryo matrisi, test ortamı ve sorumlu | [#3](https://github.com/cigdemavci/ise-infrastructure-demo/issues/3) | Etkileşim, açıklama ve çalıştırma/yayın kaynakları için kanıt |
| M3 | Bulguları gider ve yayın adayını incele | M2 sonrası | Açık kusurların kapsam/öncelik kararı | [#3](https://github.com/cigdemavci/ise-infrastructure-demo/issues/3) | Başarısız senaryolar yeniden kontrol edilmiş; reviewable kayıt hazır |
| M4 | Bakım ve değişiklik izlenebilirliği | Yeni değişikliklerde | Kabul edilmiş kaynak/yayın revisionı | [#3](https://github.com/cigdemavci/ise-infrastructure-demo/issues/3) | Pano, plan ve backlog aynı değişikliği gösteriyor |

## 5. Sorumluluk, kapasite ve efor

Mevcut GitHub assignee kayıtları panoya taşınır. Atanmamış işler atanmamış bırakılmıştır; belge yeni bir kişiye iş yükü atamaz. İş sahibi uygulama ve kanıtı, bağımsız inceleyici kabul incelemesini, proje/lab sorumlusu kapsam ve kaynak kararını üstlenir; isimler mevcut atama veya ayrı kayıtla teyit edilir.

Backlogdaki kişi-gün aralıkları ilk planlama tahminidir. Takvim süresiyle aynı değildir; veri/donanım erişimi, inceleme ve onay beklemesi ayrıca değerlendirilir. Birbiriyle örtüşen issue–PR, üst plan–alt iş ve aynı bulgu kayıtlarının eforu iki kez toplanmaz. Kaynakta olmayan efor, bütçe, son tarih ve kapasite TBD bırakılır.

## 6. Risk ve karar kaydı

| Risk / belirsizlik | Plan içindeki karşılığı |
| --- | --- |
| Temsili grafiklerin araştırma ölçümü veya üretim parametresi sanılması. | Kabul kanıtı ve iddia sınırı kaynak revisionı ile birlikte incelenir. |
| Sorumlu veya kapasite teyit edilmemiş iş | Ready’ye alınmadan sahibi ve uygulanabilir zaman dilimi belirlenir. |
| Üst/alt proje, veri veya dış kaynak bağımlılığı | Engel issue’da kaydedilir; plan kaydı çalışmayı tamamlandı saymaz. |
| Önceki dokümanın değişmesi veya PR’ın kapanması | Güncel branch/issue durumu okunur; kaynak ve linkler aynı değişiklikte güncellenir. |

## 7. Yürütme ve bakım

Her çalışma diliminin başında Ready işleri ve engeller gözden geçirilir. Bir iş başlatılınca issue kaydı ve pano; kapsam/öncelik değişince backlog ve plan; teslimde ise ilgili PR/kanıt bağlantısı güncellenir. İnceleme ve kapanış gereklilikleri mevcut depo kurallarıyla yürütülür. Bu Markdown panosu için otomatik GitHub Projects veya otomatik senkronizasyon kurulmuş değildir.

## Değişiklik kaydı

| Tarih | Değişiklik | Kanıt sınırı |
| --- | --- | --- |
| 2026-12-24 | Projeye özel plan, görev panosu ve ilgili issue eşlemeleri eklendi. | Kaynak iş durumları, gereksinimler ve önceki ayrıntılı planlar korundu; yeni ürün/test/onay sonucu üretilmedi. |
