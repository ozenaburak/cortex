# UI/UX Guidelines — CORTEX Design System v0.2

## İlkeler
Masaüstü öncelikli, Türkçe, yoğun ama sakin kurumsal çalışma ekranı. Kurgusal marka; gerçek şirket logosu yok. Her ekranda 'DEMO · SENTETİK VERİ'. Durum sadece renkle verilmez. Asıl aksiyonlar belirgin; süs grafiklerinden kaçın. Mentörün ekran içeriği tercihi bilinmediğinden bu bir tasarım hipotezidir.

## Görsel token'lar
| Token | Değer | Kullanım |
|---|---|---|
| background | #F4F6F9 | Ana zemin |
| surface | #FFFFFF | Paneller |
| sidebar | #172B45 | Navigasyon |
| primary | #245B9E | Birincil aksiyon |
| text | #172B45 | Gövde |
| muted | #536579 | Meta |
| border | #DCE3EB | Ayırıcı |
| danger | #A92D35 | Gecikme/engelli |
| warning | #865B13 | Bekleyen/eski |
| success | #206D4C | Tamamlandı |

Font: system-ui / Segoe UI. Gövde 14–15 px, başlık 22–26 px, tabular numbers. Spacing 4/8/12/16/24/32, radius 6–10 px. Metin kontrastı WCAG AA hedefi (test et); klavye focus halkası, accessible label, tablo başlıkları, semantic landmark. 1280–1440 px masaüstünde rahat; 768 px altında sidebar açılır/kapanır, tablo yatay kaydırılabilir, detay paneli tam genişlik.

## Navigasyon
`/` Kokpit, `/works` Faaliyetler, `/works/:id` Faaliyet detayı, `/relationships` İlişkiler, `/memory` Kurumsal Hafıza, `/actions` Görevler (liste/pano), `/analytics` Analitik (kaynaklar alt görünümü). Arşiv filtreli liste. Header: sayfa adı, demo etiketi, veri güncellik bilgisi (gerçek backend varsa). S1-01 placeholder sayfaları açıkça 'Henüz geliştirilmedi' desin; navigasyon ve sağlık bilgisi gerçek işlev.

## Ana ekran — attention-first çalışma alanı
Görsel ve etkileşim referansı: `design/cockpit_preview.html`. Bağımsız demo; gerçek uygulama değil. Ana ekran bir rapor sayfası değil, çalışma yüzeyidir.
- Üst bar: günün bağlamı, arama, + yeni faaliyet; sürekli demo etiketi. Kaynak güncelliği veri üretim zamanından ayrı.
- Birinci satır: aktif iş, gecikmiş iş, bekleyen karar ve gecikmiş görev sayıları. Tıklama ilgili filtreye gider; sayılar örtüşebilir. Bilinmeyen ayrı işaret.
- Sol/merkez: “Yönetim odağı” en fazla ilk 3 iş, gerekçesi ve sonraki adım; tam portföye erişim. Dikkat sırası öneri: gecikmiş/engelli önce, bekleyen karar sonra, eksik veya eski bilgi sonra; aynı iş tek kayıt; eşitlikte öncelik, tarih, ID. Skor gizli değil; kullanıcı filtreleyebilir.
- Portföy: hızlı arama/durum filtresi, satır seçimi. Sağ bağlam paneli: seçilen işin durumu, sahibi, tarihi, güncelliği; geçmiş, sonraki görev, ilişkiler, karar; detay/aksiyon düzenleme kısayolu. Ana ekrandan ayrılmadan bağlam.
- Alt analitik şerit: seçilen bir KPI için dönemsel hedef/gerçekleşme trendi ve veri kaynağı/son başarılı aktarım. Grafik erişilebilir tabloya iner; diğer KPI'lar Analitik'te. Operasyonel ve dönemsel metrikleri karıştırma.
- 1440 px genişlikte 212 px navigasyon; ana alan yaklaşık 2/3 + 1/3 detay; 1280 px'de detay daralır, daha küçükte altına geçer. Renk yalnız durum veya vurgu için; gölgeler minimal. Sayfalar arası görsel süreklilik.
- Görev ekranı: aynı `actions` kaydı için liste/Kanban; durumu klavye ile düzenle; drag-drop opsiyonel, zorunlu değil. Görev faaliyetle bağlı; bağımsız iş ihtiyacı V01 ile açık.
- Analitik: kaynak seçimi, aktarım önizleme/commit, dönem ve gösterge filtreleri, hedef-gerçekleşme, trend, ham tablo ve kaynak izi. Veri yoksa çizgi uydurma; null boşluk, 0 değer. Yenileme tetiklenmesi ve veri dönemi ayrı.

## Faaliyet detay ekranı
Başlık, tür, durum, öncelik, sorumlu, hedef tarih, son güncelleme, kaynak etiketi; birincil aksiyon 'Gelişme ekle' veya 'Düzenle'. Sekmeler: Genel Bakış, Paydaşlar, Geçmiş ve Kararlar, Aksiyonlar, Bağımlılıklar. Aktif işte kapanış engeli varsa açıklayıcı uyarı. Progress yalnız uygun projelerde; bilinmeyen değer em dash + metin. Paydaş rolleri 'Dahil olanlar', 'Etkilenenler', 'Bilgilendirilenler' (rol çakışmaları gösterilebilir). Bağımlılık okları yönlü; doğrudan ve dolaylı ayrı. Geçmiş zaman çizelgesinde olay zamanı ve kayıt zamanı ayrı.

## Liste/form davranışı
- Arama ve filtre URL state veya açık state ile korunur; temizleme, sonuç adedi, sayfalama. Liste kolonları: ad, tür, durum, öncelik, sahip, hedef, güncellik, uyarı.
- Formlar: zorunlu alan işaretli, Türkçe hata, kaydetme sırasında buton disabled, başarılı kayıt görünür. Kaydedilmeyen değişiklikte çıkış uyarısı. Arşiv veya ilişki kaldırmada açık onay.
- Loading skeleton, boş durum (henüz kayıt yok / filtre sonucu yok ayrımı), hata ve retry. Sağlık kontrolü hatası veri yok şeklinde sunulmaz. Fake loading/sahte sayı yok.
- Tablo satırı klavye ile açılır; form label; alert role; tooltips tek bilgi kaynağı değil; renk körlüğünde okunur. Grafik kullanılacaksa erişilebilir tablo alternatifi.
- Öncelik varsayılan normal; owner, tarih ve güncelleme yoksa 'Belirtilmedi'. Unknown ilişkiler asla 'etki yok' olarak görünmez.

## Demo test senaryosu
Yönetici kokpitte eski kayıt kartına tıklar, veri standardizasyonu işini açar; paydaş/karar/aksiyon ve ardıl listelerini inceler; gelişme ekleyip yeniden yükler; kayıt korunur ve eski kayıt sayısı güncellenir. İlk skeleton bu senaryonun sadece navigasyon kısmını içerir.
