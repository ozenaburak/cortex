# Native Analytics — sentetik veri sözleşmesi v0.2
E19: CORTEX veriyi çekmeli ve görselleştirmeli. MVP yorumumuz: kullanıcı tetiklemeli yerel sentetik Excel (.xlsx) veya CSV aktarımı, doğrulama, saklama ve grafik. Otomatik bağlantı/yapılandırma ve zamanlama henüz açık; gerçek Excel erişimi yok.

## İlk kaynak şeması (V)
Tek tablo, ilk satır başlık. CSV UTF-8, virgül ayracı, ondalık nokta; XLSX tek `Metrics` sayfası, literal değerler; tarih ISO metni veya açık Excel tarih hücresi, formül yok. Alanlar `metric_id,period_start,period_end,target,actual,observed_at`. Tanımlar `sample_data/metric_definitions.json`. Boş actual/target = null; gözlem zamanı boşsa bilinmiyor. Aynı metric/dönem anahtarı tekil. Yön, birim ve agregasyon metric tanımında. Batch SHA256 ve satır numarasıyla izlenir. İlk örnekte aylık gözlem ve yüzde, ancak bunlar kurumun gerçek KPI'ları değildir.

## Akış
1. Kaynak seç → sentetik onayı → parse & schema → normalize → satır ve çakışma kontrolü → önizleme. Hata varsa commit yok.
2. Kullanıcı onaylar; tek transaction ile batch ve gözlemler kaydedilir. Aynı içerik tekrarında no-op. Farklı içerik aynı metric/dönem anahtarına çakışırsa reddedilir; düzeltme/revision sonraki iş.
3. Kaynak ekranı son başarılı aktarım, dosya etiketi, hata ve dönemleri gösterir. Yeni ölçüm gelmedikçe çekme/rapor yenileme işin gerçek durumunu değiştirmez.
4. Analitik dönem/gösterge filtreleri ile hedef/gerçekleşme trendi ve kaynak satırına iniş sağlar. Dashboard'da operasyonel metrik ayrı, dönemsel KPI ayrı.

## Formül
Fark = actual − target, aynı birim; yüzde için yüzde puan. Yüksek iyi yönünde actual>=target ise hedef karşılandı; düşük iyi yönünde actual<=target. Eksik hedef veya gerçekleşme: bilinmiyor. 0 geçerli, sıfıra bölme yok. Birden fazla dönemi tek ortalamaya dönüştürme; aggregation=none. Grafik seri boşluklarını bağlayarak yanlış veri üretme. Birim, dönem, observed_at ve imported_at açıklaması; grafik için erişilebilir tablo. Yüzde ilerleme yalnız projeye özgü; kurumsal KPI ile eşanlamlı değil.

## Gerçek geçişte gerekli
Excel kolonları, KPI ölçüm/hesaplama sözlüğü, geçerli veri sahibi, yenileme yöntemi ve SLA, veri sınıflandırma, geçmiş düzeltme/çakışma politikası, paralel kıyas ve geri dönüş. Power BI'ın gerçek hesapları doğrulanmadan birebir sonuç garantisi yok. Yetkili yerel/kurumsal kaynak otomasyonu F-09; BT ve güvenlik onayı gerekir.
