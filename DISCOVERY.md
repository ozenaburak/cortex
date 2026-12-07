# Discovery — mevcut durum, kanıtlar ve açık sorular

## Kanıt sınıfları
- **B (Bildirildi):** Kullanıcının paylaşılabilir görüşme notunda açıkça bulunan ifade. Bağımsız denetim veya resmî gereksinim onayı değildir.
- **K (Kısmi/belirsiz):** Bir konuya cevap var fakat kapsam, yöntem veya örnek eksik.
- **A (Açık):** Yanıt alınmadı.
- **Ç (Çıkarım):** Analitik yorum; hipotez olarak doğrulanacak.
- **T (Tasarım önerisi):** Geliştirme tercihi; mentörün kesin talebi değildir.

## Görüşme kaydı E01–E15
Kaynak: kullanıcı tarafından aktarılan 15 soruluk ilk ihtiyaç analizi. Aşağıda yalnızca genel, paylaşılabilir iş süreci özeti bulunur; herhangi bir kurum içi kayıt veya ekran kopyalanmamıştır. Örnek veri seti bu bulguların gerçek kayıtları değildir.

| ID | Soru | Bulgular | Statü |
|---|---|---|---|
| E01 | İş kategorileri | Bilinmiyor. | A |
| E02 | Yaşam döngüsü | E-posta → To-Do kaydı → Excel gelişmeleri → Power BI performansı şeklinde anlatıldı. | B |
| E03 | Platformlar | E-posta, Excel, Trello, Power BI. Trello görev yönetimi için kullanılıyor (E16); To-Do ile eşleşme ayrıntısı açık. | B |
| E04 | En çok zaman alan işler | Bilinmiyor; süre ölçülmedi. | A |
| E05 | Güncel durum | Mevcut sistemde gözlenemediği; çeyrek veya proje bitiş verisi girildiğinde performans göstergelerinin ortaya çıktığı belirtildi. | B |
| E06 | Somut zor iş | Genel olarak bütün işler; somut örnek verilmedi. | K |
| E07 | Kimler dahil/etkileniyor | Sistematik tespit yöntemi bilinmiyor. Yokluğu kesinleştirilmedi. | K |
| E08 | Gecikmenin diğer işlere etkisi | Böyle bir sistem bulunmadığı belirtildi. | B |
| E09 | Geçmiş çalışma/karar erişimi | Bu amaca yönelik sistem bulunmadığı belirtildi; kayıtların hiç olmadığı anlamına gelmez. | B |
| E10 | Toplantı kararları/aksiyonlar | Toplantılarda not alınıyor. Sonraki yapı ve takip yöntemi belirsiz. | B |
| E11 | Anlık yönetim bilgi talebi | Hazırlama şekli bilinmiyor. | A |
| E12 | Otomasyon beklentileri | Bilinmiyor. | A |
| E13 | Tek ekran içeriği | Öncelikli içerik bilinmiyor. | A |
| E14 | Kullanıcı kapsamı | Bilinmiyor. | A |
| E15 | En önemli üç özellik | Bilinmiyor. | A |

Ön görüşme E00: bütün işleri tek ekranda görme ve yönetme, kimlerin dahil/etkilendiği, geçmiş ve gelecek adımlar, farklı platformlar ve manuel ilerleme ihtiyacı ifade edildi. Çözüm biçimi/ekranı onaylanmadı.

## AS-IS v0.2
```mermaid
flowchart TD
  A[E-posta talebi] --> B[To-Do listesine kayıt]
  B --> C[Excel üzerinde gelişmelerin yazılması]
  C -->|Excel veri kaynağı| D[Power BI performans izleme]
  E[Çeyrek veya proje bitiş verisi] --> D
  F[Trello: görev yönetimi] -. İlişki araştırılacak .-> B
  G[Toplantı notları] -. Bağlantı araştırılacak .-> C
```
Oklar E02 anlatımının iş sırasını temsil eder, API/veri akışı olduğunu iddia etmez. Son durum güncelliğinin nedeni, güncelleme sahipleri, sistemler arasındaki eşleme, kapanış, onay ve arşiv aşamaları henüz bilinmiyor.

## Problem envanteri
| ID | Problem / hipotez | Kanıt | Statü | Önerilen etki |
|---|---|---|---|---|
| P01 | Bilgi parçalanması | E00,E02,E03 | B | Arama ve konsolidasyon yükü olası |
| P02 | Güncel faaliyet görünürlüğü yetersiz | E05 | B | Müdahale gecikebilir |
| P03 | Manuel işlem yükü | E00,E02,E10 | B; büyüklük bilinmiyor | Hata/tekrar olası |
| P04 | Paydaş/etki görünürlüğü belirsiz | E00,E07 | K | Koordinasyon riski hipotezi |
| P05 | İşler arası etki analizi yok | E08 | B | Zincirleme etkiler gözden kaçabilir |
| P06 | Geçmişe erişim için sistem yok | E09 | B | Karar izlenebilirliği azalabilir |
| P07 | Toplantı notları ayrı; aksiyon izlenebilirliği belirsiz | E10 | K | Takip kopukluğu hipotezi |
| P08 | Dönemsel sonuç görünürlüğü | E05 | B | Süreç içi erken uyarı eksikliği olabilir |

Kök neden hipotezleri: ortak faaliyet kimliğinin eksikliği, güncelleme sürecinin standardize olmaması, sistemler arası kopukluk, ilişki/karar veri modelinin bulunmaması. Bunların hiçbirisi henüz kök neden olarak ispatlanmadı. Mentör Trello’yu kullanışlı bulmuyor (E18); bu tercih teknik yetersizlik kanıtı değildir.

## Sonraki keşif
Bir anonim/sentetik temsili iş üzerinden aynı akışı izlemek; Excel alanları, Trello kart yapısı, Power BI besleme yöntemi, güncelleme sahibi, yönetim raporu formatı ve kapanış sürecini doğrulamak. Mevcut araçların hangi işlevlerinin devralınacağını ve Excel veri sözleşmesini belirlemek. Ayrıntılı soru/kabul günlüğü: VALIDATION_LOG.md.

## İkinci görüşme / yeni bildirimler (v0.2)
| ID | Kullanıcının aktardığı bulgu | Statü |
|---|---|---|
| E16 | Trello görev yönetimi için kullanılıyor. | B |
| E17 | Power BI veriyi Excel'den çekiyor. | B |
| E18 | Mentör Trello'yu kullanışlı bulmuyor; CORTEX'in görev yönetimini kendi içinde barındırmasını istiyor. | B |
| E19 | Mentör CORTEX'in veriyi çekip kendi içinde görselleştirmesini istiyor; ayrı Power BI kullanımı hedeflenmiyor. | B |
| E20 | Kullanıcı ARCA–ORDO–IMAGO yaklaşımını ve daha etkili ana ekranı istiyor. | B (ürün sahibinin tasarım yönü) |

E18/E19 fonksiyon sahipliği için doğrudan ihtiyaç kanıtıdır; bütün Trello/Power BI özelliklerinin eşdeğerliği, Excel dosya şeması, canlı bağlantı, yenileme SLA'sı, lisans, gerçek kullanım ve geçiş onayı değildir. Excel → Power BI bağlantısının türü ve yenileme sıklığı açık. E-posta ve toplantı notlarının tam iş akışı hâlâ açık. Yeni problem P09: görev ve analitik işlevlerinin parçalı deneyimi (E18–19, bildirildi); hedef tek çalışma alanı. P10: dönemsel veri girişinin güncel görünürlüğü sınırlaması (E05/E17, nedenleri açık); aktarım otomasyonu tek başına taze veri yaratmaz.
