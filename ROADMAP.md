# Roadmap — kontrollü geliştirme

Bu zaman taahhüdü değil, bağımlılık sırasıdır. Kullanıcının çalışma kapasitesi, geliştirme ortamı ve mentör doğrulaması bilinmediğinden hafta tahmini verilmez.

| Aşama | Teslim | Çıkış kapısı |
|---|---|---|
| Sprint 0 | Bu dokümantasyon ve sentetik fixture | Kullanıcı kapsamı okur, ilk kartı başlatır |
| Sprint 1 | S1-01 skeleton, S1-02 altyapı | Local health, rota, migration, temel seed test |
| Sprint 2 | İş yönetimi ve filtreler | Kalıcı CRUD, doğru durum ve güncellik |
| Sprint 3 | Paydaş yönetimi | Rol ve unknown ayrımı |
| Sprint 4 | Kurumsal hafıza | Gelişme, toplantı, karar ve iz |
| Sprint 5 | Görev ve aksiyon yönetimi | Liste/Kanban, öncelik, sahip/tarih, kapanış kuralı |
| Sprint 6 | Bağımlılıklar | Yön, döngü, olası etki |
| Sprint 7 | Kokpit + veri aktarımı + yerel analitik | Kaynaklı dinamik ölçüler, doğrulamalı sentetik Excel/CSV, filtreli trend ve hedef/gerçekleşme |
| Sprint 8 | Test ve demo | Teknik test ve kullanıcı geri bildirimi |
| Gate | Geçiş kapsamı ve izin | Gerçek veri/entegrasyon öncesi BT/sponsor kararı |

## Ürün ölçüm planı (baseline henüz yok)
Kurum onayıyla, gerçek içerik toplamadan süre/işlem sayısı gibi agregat ölçüleri kurum içinde ölç. Aynı görev, karşılaştırılabilir iş karmaşıklığı ve aynı katılımcı ile önce/sonra. Örneklem, eksik kayıt, ölçüm aralığı ve gözlem yanlılığını belirt. Sentetik pilot kazanımları gerçek tasarruf olarak genellenmez.

| KPI | Tanım | Ölçüm yöntemi |
|---|---|---|
| Bilgiye erişim | Medyan ve p90 görev süresi, dk | 3–5 temsilî görev; aynı başlangıç/bitiş tanımı |
| Rapor hazırlama | Hazırlık başlangıcı→teslim, dk | Aktif çalışma ve bekleme ayrı |
| Tekrarlı veri girişi | Aynı alanın farklı platformlarda yeniden giriş adedi / iş | Süreç gözlemi |
| Güncel kayıt oranı | Güncelleme ≤ eşik olan aktif işler / tüm aktif işler | Bilinmeyen güncelleme payını ayrıca göster |
| Paydaş kapsamı | Reviewed paydaş kaydı olan aktif işler / aktif işler | Reviewed gerçek doğruluk garantisi değil |
| Karar izlenebilirliği | İşe bağlı, tarih/durum ve gerekçesi bulunan final karar / final karar | Eksik bilgi ayrı |
| Gecikmiş aksiyon oranı | Gecikmiş açık aksiyon / açık aksiyon | Tarihi eksik payı ayrı |
| Kullanıcı kabulü | Temel görev başarısı ve kısa geri bildirim | 1–5 değerlendirme + nitel gerekçe |

Payda sıfırsa N/A; sıfır oran değildir. Hedefler mentörle baseline sonrası belirlenir. Haftalık proje günlüğüne değişiklik, karar, test ve açık risk girilir; yeni özellikler backlog'a alınır.

v0.2 ölçümleri: görev başına platform değişimi, tekrarlı giriş sayısı, aktarım hata/tekrar oranı, kaynak ölçüm yaşı ve aktarım yaşı, grafik→kaynak satırı erişim süresi. Tasarım prototipi için görev bazlı kullanıcı testi: geciken iş bulma, karar açma, sonraki adımı tespit etme, KPI dönemini ve kaynağı açıklama. Gerçek fayda iddiası için önce baseline.
