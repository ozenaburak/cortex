# MVP Scope — sentetik, yerel prototip

## Kapsam ve hipotez
Birincil kullanıcı, faaliyet portföyünü yöneten tek bir koordinasyon yöneticisi olarak varsayılır. Amaç bütün şirketi dijitalleştirmek değil, bir işin güncel durumu + kimler + geçmiş + gelecek + bağımlılık sorularını bir arayüzde çözmeyi denemektir. Görev ve analitik işlev devri E18–E19 ile bildirildi; ayrıntılı MVP ve ekran henüz onaylanmadı.

| Modül | İlk sürümde | Dışarıda |
|---|---|---|
| M01 Executive Cockpit | Türetilmiş özet, gecikme/eski kayıt/karar filtreleri | Kurumsal gerçek KPI, tahmin |
| M02 Work Management | CRUD (silme yerine arşiv), durum, sahip, arama/filtre | Karmaşık BPM, otomatik e-posta |
| M03 Relationship Management | Paydaş rolleri, doğrudan/yayılımlı bağımlılık listesi | İnteraktif ağ grafiği, otomatik çıkarım |
| M04 Corporate Memory | Gelişme, toplantı, karar ve kronolojik geçmiş | Doküman içeriği, semantik arama |
| M05 Action Management | Birden çok görev/aksiyon, sorumlu, son tarih, öncelik, tamamlanma, gecikme, liste ve Kanban | Bildirim servisi, takvim entegrasyonu |
| M06 Analytics & Sources | Sentetik Excel/CSV aktarımı, kaynak güncelliği, dönemsel hedef/gerçekleşme, filtreli grafikler ve tablo | Canlı kurumsal bağlantı, Power BI özellik eşdeğerliği |

## TO-BE aday iş akışı
```mermaid
flowchart TD
  A[Talep veya iş fark edilir] --> B[Tekil faaliyet oluştur veya mevcut işe bağla]
  B --> C[Sorumlu, durum, tarih, paydaş bilgisi]
  C --> D[Aksiyon, gelişme ve kararları kaydet]
  D --> E[Bağımlılıkları ve olası etkileri incele]
  E --> F[Kokpit üzerinden güncellik ve istisnaları izle]
  F --> G{İş tamamlandı mı?}
  G -- Hayır --> D
  G -- Evet --> H[Kapat ve geçmişi sakla]
```
Bu akış sentetik prototipte manuel kayıtla sınanır. Gerçek kullanımda kayıt kaynağı ve sorumlusu belirlenmeden yeni bir manuel takip katmanı önerilmez. Trello ve Power BI işlevlerini CORTEX içinde sağlama ürün hedefidir; gerçek araçları kapatma/geçiş kararı alınmadı.

## Ana senaryolar
- UC01: Kullanıcı yeni faaliyet ekler; zorunlu alanlar doğrulanır; kimlik otomatik oluşur; yeniden yüklemede korunur.
- UC02: Kokpitten gecikmiş işe gider, son gelişmeyi, son güncellemeyi, sorumluyu ve aksiyonları görür; yeni gelişme ekler.
- UC03: Paydaşları rol bazında düzenler; etkilenenler dahil olanlardan ayrıdır; kayıtsız paydaşlar 'Belirtilmedi' görünür.
- UC04: Toplantı notunu ve kararını ilgili işe bağlar; geçmişi zaman sırasıyla inceler. Karar bekliyor ise gerekçe ve durum ayrı görünür.
- UC05: Aksiyon oluşturur ve kapatır; gecikme ölçüsü güncellenir; açık aksiyonlar varken faaliyet kapatma uyarısı/engeli görür.
- UC06: A→B→C bağımlılığına bakar; A'da gecikme varsa B/C potansiyel etkilenen olarak görünür, sistem kesin gecikme tahmini yapmaz.
- UC07: Arşivlenmiş faaliyeti arşiv filtresiyle bulur; aktif metrikleri etkilemez; eski karar ve ilişkiler korunur.

## Kapsam sınırları
Yerel, tek kullanıcı, sentetik veri, yalnız kontrollü sentetik Excel/CSV dosya aktarımı, e-posta/Trello/Power BI API yok, internet runtime yok, gerçek kurumsal KPI hesaplama yok; sentetik KPI hesaplama var. Yapay zekâ, RAG, otomatik öneri ve risk tahmini yok. Üretim erişimi ve yetkilendirme bu MVP'nin parçası değildir; güvenlik iddiası yapılamaz.

## Pilot geçişi
İş senaryoları ve kabul testleri tamamlandığında sentetik veriyle mentör gösterimi yapılabilir (izinli ortamda). Kullanıcıdan ek veri toplama yerine gözlem ve görüşme yapılır. Sonraki karar: mevcut görev ve rapor kayıtları hangi kapsamda taşınacak, gerçek Excel kaynağı nasıl yetkili biçimde okunacak? Onay yoksa gerçek kullanım başlamaz.

## Yeni dikey senaryolar
- UC08: Görev oluştur, ilgili faaliyete bağla, liste/pano arasında geç; durum değişimini klavye ile yap, aynı kayıt ve history her görünümde güncellensin.
- UC09: Sentetik Excel/CSV dosyasını seç, önizle, eşlemeyi doğrula, aktarımı onayla; hata varsa atomik reddet; aynı dosyayı tekrar aktarınca çoğaltma.
- UC10: Dönem ve gösterge filtrele, hedef/gerçekleşme ile trendi görüntüle, kaynağa/tabloya in; veri güncellenmemişse bunu açıkça gör. Power BI gerektirmez.
- UC11: Kokpitte müdahale gerektiren işi aç; geçmiş/şimdi/sonraki adım ve doğrudan/dolaylı etkiyi aynı çalışma alanında incele. Öncelik sıralaması açıklanabilir.

İlk iterasyon S1-01: UI iskeleti ve gerçek health; bağımsız HTML tasarım prototipi görsel referans, çalışan kurumsal uygulama değil. İşlevler sonraki kartlarda yapılır.
