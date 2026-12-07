# Project Vision — v0.2

## Problem
Görüşmede bildirilen mevcut yapıda talepler e-posta ile geliyor, To-Do listesine kaydediliyor, gelişmeler Excel'de tutuluyor ve Power BI'dan dönemsel performans izleniyor. Trello görev yönetimi için kullanılıyor; Power BI veriyi Excel’den alıyor. Mentör iki işlevin CORTEX içinde olmasını istiyor (E16–E19). Güncel durumun bütünleşik görünürlüğü, geçmiş karar erişimi ve bağımlılık takibi yetersiz olarak bildirildi. Bu gözlemler kurumsal denetimle doğrulanmış gerçekler değil, paylaşılan görüşme bulgularıdır.

## Product statement
CORTEX, mevcut araçların üzerine yeni bir manuel kayıt yükü getirmeden, faaliyet merkezli bir bilgi ve yönetim yapısı kurmayı hedefler. İlk ürün, yerel sentetik veriyle bu yaklaşımın kullanılabilirliğini test eder; gerçek entegrasyonlar sonraki karar kapısına bağlıdır.

## Kullanıcı ve Jobs-to-be-done
Birincil persona (varsayım): çok sayıda işi izleyen koordinasyon yöneticisi. GMY'ye bilgi sunma bağlamı mevcut görüşme öncesi konuşmada belirtilmiştir; hangi raporların istendiği bilinmiyor. İkincil persona olarak iş sorumluları ve yönetim okuyucuları ileride değerlendirilebilir. İlk prototip tek kullanıcıdır.

| İş ihtiyacı | Beklenen sonuç |
|---|---|
| Tüm aktif işleri tek yerde gözden geçirmek | Öncelik ve sonraki adım görünür |
| Bir işin taraflarını anlamak | Dahil olan ile etkilenen ayrıştırılır |
| Geçmişi yeniden kurmak | Gelişmeler, kararlar ve kaynak referansları bulunur |
| Sonraki adımı yönetmek | Aksiyon, sorumlu, tarih ve bekleyen karar görünür |
| Bir işin değişiminin etkisini anlamak | Kayıtlı bağımlılıklara göre olası etkiler listelenir |

## İlk başarı tanımı
Bir yönetici, sentetik 6 iş üzerinden seçili işin durumunu, güncelliğini, paydaşlarını, geçmişini ve sonraki adımını aynı uygulamada bulabilmeli; yeni gelişme ekleyip aksiyon durumunu değiştirebilmeli; bağımlılıkları inceleyebilmelidir. Bu teknik kabul, mentör onayının veya gerçek iş gücü tasarrufunun kanıtı değildir.

## Ürün ilkeleri
- İş yönetimi, sadece grafik veya KPI görüntüleme değildir.
- Bilginin kaynağı, güncelliği ve sorumluluğu görünür olmalı; eksik veri açıkça belirtilmeli.
- İş türü elverişli değilse ilerleme yüzdesi zorunlu değildir.
- Karar, etki ve bağımlılık semantiği birbirinden ayrılmalı; otomatik çıkarımlar kesin gerçek gibi sunulmamalı.
- Bir işi güncellemek kolay olmalı; kullanıcıdan aynı veriyi birden fazla yere girmesi beklenmemeli (gerçek uygulamada entegrasyon/fonksiyon sahipliği kararı gerektirir).
- Önce sentetik pilot; sonra geçiş kapsamı, izinler, güvenlik ve sürdürülebilirlik değerlendirilir.

## Non-goals
Şirket genelinde ERP, portföy finansmanı, Power BI veya Trello’nun bütün özelliklerini kopyalamak, onaysız gerçek performans KPI metodolojisini değiştirmek, bütün e-postaları toplamak, kişisel performans gözetimi, otomatik karar almak veya üretim ortamına yayınlamak değil.

## v0.2 ürün yönü
CORTEX görevlerin ve aksiyonların ana yönetim aracı; Excel tabanlı analitiğin kendi arayüzünde sunulduğu kokpit olarak tasarlanacak. E-posta başlangıçta korunur. Excel performans ölçümlerinin kaynak dosyası olarak kalabilir; CORTEX kendi görev verisinin sahibidir. Gerçek geçiş kararları ve alan bazlı kaynak otoritesi açık. Başarı: görev oluşturma/düzenleme/pano, faaliyet geçmişi, paydaş ve etki, sentetik Excel aktarımı ve filtrelenebilir yerel grafikler; hiçbir işlem Power BI veya Trello uygulamasını açmayı gerektirmez. ARCA–ORDO–IMAGO tasarım kuralları DESIGN_PHILOSOPHY.md'de.
