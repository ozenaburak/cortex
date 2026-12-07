# ARCA–ORDO–IMAGO — CORTEX tasarım ilkeleri
Bu belge kullanıcının seçtiği prensiplerin proje için operasyonel yorumudur; kurumsal onay veya yazarın resmî yazılım mimarisi değildir.

| İlke | Ürün kuralı | Teknik karşılık | Kabul |
|---|---|---|---|
| ARCA | Gereken bilgi, tek giriş, kaynak izi | Şema doğrulama, kaynak batch, hash, eksik bilgi, kapsam sınırı | AC28–30, 34 |
| ORDO | Görev, faaliyet, paydaş, karar ve bağımlılık düzeni | Tek action kaydı, state transition, relational model, atomik olay kaydı | AC11–20,26–27 |
| IMAGO | Geçmiş/şimdi/gelecek temsili, güvenilir analitik | Kokpit read model, ölçüm serisi, etkilenebilir ardıllar, gelecekte izole senaryo | AC20–22,31–35 |

ARCA önce seçim: her e-postayı veya dokümanı toplama. ORDO önce işletim: kullanıcının aynı veriyi iki kez güncellemesini isteme. IMAGO önce doğrulanmış temsil: nedensellik veya tahmin iddiası yok. Excel aktarımı ile operasyonel görev kaydı ayrıdır. Üç katman fiziksel servis değil; modüler monolit içinde sorumluluklar. Tarihçe mevcut history_events ile, ayrı event sourcing altyapısı yok. Düzensizlik endeksi, kapasite optimizasyonu ve simülasyon sonraki hipotezler; ölçüm ve parametre onayı gerekir. Geliştirme kartı başına ihtiyaç, bütünlük ve test kontrolü yapılır. Her varsayım açıkça işaretlenir.
