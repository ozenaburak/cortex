# Validation Log — açık sorular ve mentör onayı

E18–E19 işlev devri mentör isteği olarak kullanıcı tarafından bildirildi. Resmî şartname ve gerçek dağıtım onayı kaydedilmedi. İlk görüşme bulguları DISCOVERY E01–15'te. Aşağıdaki doğrulamalar sentetik örnek veya izinli kurum içi gözlemle yapılmalı; iç dosyalar depoya kopyalanmamalı. P0 gerçek uygulama tasarımı/entegrasyon öncesi kritik; yerel sentetik iskeletin başlamasını engellemez.

| ID | Açık soru / test | Öncelik | Etkilediği karar | Durum |
|---|---|---|---|---|
| V01 | Faaliyet tipleri, hiyerarşi, bir işin başlangıç ve bitişi? | P0 | FR01,02 / type enum | Açık |
| V02 | Trello görev yönetimi rolü doğrulandı; kart alanları, pano durumları, To-Do eşleşmesi, taşınacak görev kapsamı? | P0 | ADR-02, FR15,19 | Açık |
| V03 | Excel → Power BI kaynak doğrulandı; kolonlar, KPI formülleri, periyot/yenileme ve veri üretimi neden seyrek? | P0 | FR03,15,16,23,24 / source ownership | Açık |
| V04 | Güncel bilgiyi kim, hangi olayda ve sıklıkta girecek? | P0 | FR03, NFR10, ADR-06 | Açık |
| V05 | Sadece yönetici mi, iş sorumluları ve GMY de mi? Yazma/okuma rollerinin sınırı? | P0 | UR04, NFR03, FR21 | Açık |
| V06 | En önemli 3 problem ve tek ekranda ilk görmek istediği 3 bilgi? | P0 | FR12, UI, MVP | Açık |
| V07 | Onaylı geliştirme ortamı, uygulama/entegrasyon izinleri, bakım sahibi? | P0 | ADR-02, GATE-PROD | Açık |
| V08 | Toplantı, karar, aksiyon ilişkileri; kapatma/onay, çoklu iş bağlantısı ve paydaş rolleri? | P1 | FR04–08, ADR-07/12 | Açık |
| V09 | Hangi bağımlılıklar anlamlı? Döngü olabilir mi? 'Etkilenen' tanımı? | P1 | FR11, ADR-04 | Açık |
| V10 | GMY anlık bilgi istediğinde ne hazırlanıyor, format ve süresi? | P1 | FR12,18 | Açık |
| V11 | Bilgi arama, durum güncelleme, rapor hazırlama ve çift giriş süreleri? | P1 | BR05 / baseline | Açık |
| V12 | Otomasyon beklentileri ve en çok zaman alan tekrarlar? | P1 | FR14,15,19 | Açık |
| V13 | Trello ve Power BI işlev devri bildirildi; hangi zorunlu işlevler, taşınacak veriler ve paralel geçiş koşulları var? | P0 | build vs configure vs integrate | Açık |
| V14 | İdeal ekranı ve sentetik kullanıcı görevlerini mentörle test et. | P1 | UI, kabul | Açık |

## Önerilen bir sonraki görüşme
Tek temsilî iş üzerinden talep → kayıt → gelişme → performans → karar/aksiyon → kapanış akışını incele. Önce V01–V07, V13. Sonra en önemli üç problemi sıralat. Veri içeriği değil, izinli süreç yapısı ve kullanıcı beklentisi yeterli. İşlev devri hedefini koru; gerçek geçişi doğrula.

## Kayıt şablonu
| Tarih | V/FR ID | Görüşme/kanıt (paylaşılabilir özet) | Karar | Onaylayan rol | Belge değişikliği |
|---|---|---|---|---|---|
| — | — | — | Açık | — | — |

Onay statüleri: Açık, Hipotez doğrulandı, Gereksinim onaylandı, Reddedildi, Ertelendi. Karar verenin kimliğini gerçek adla değil rolüyle kaydet. Belge güncellemesi ve test değişikliği izlenebilir olmalı.

| ID | Yeni açık karar | Öncelik | Durum |
|---|---|---|---|
| V15 | Trello'da vazgeçilmez görev işlevleri: pano/listeler, checklist, etiket, tarih, atama, yorum, tekrar? Hangileri zorunlu? | P0 | Açık |
| V16 | Excel sayfa/kolon/tür, satır anahtarı, formüllerin değeri, hedef/gerçekleşme ve dönem tanımı, KPI yönü | P0 | Açık |
| V17 | Veri kaynağı sahibi, gerçek dosyanın konumu ve yetkili yenileme yöntemi; elle tetikleme yeterli mi? | P0 | Açık |
| V18 | Ana ekran dikkat sırası ve 3 gerçek kullanıcı senaryosu; tasarım prototipi değerlendirmesi | P1 | Açık |
| V19 | Trello/Power BI kullanımını bırakma koşulları, karşılaştırmalı doğruluk ve geri dönüş planı | P0 (gerçek geçiş) | Açık |
