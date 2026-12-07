# Decision Log — v0.2

Tüm kararlar başlangıç önerisidir, yalnızca güvenlik sınırı kesin çalışma kuralıdır. Kurumsal standart veya mentör onayı değildir. ADR değişiminde eski kayıt silinmez; superseded ve yeni ADR referansı eklenir.

| ADR | Karar | Gerekçe / alternatif | Durum / yeniden değerlendirme |
|---|---|---|---|
| ADR-01 | Yerel tek kullanıcı, sentetik veri | Hızlı güvenli konsept; gerçek çok kullanıcı yüksek risk | Prototip kuralı; üretim gate |
| ADR-02 | React/TS/Vite + FastAPI + SQLite | Önceki tasarım önerisi, ayrılabilir katmanlar; Power Platform/mevcut araçlar ve tek stack alternatifleri | Öneri; S1-01 araç uyumu, kurumsal fizibilite |
| ADR-03 | Work Item merkezli ilişkisel model | SQL yeterli; graph DB erken karmaşıklık | Öneri; keşif ve veri hacmi sonrası |
| ADR-04 | Olası bağımlılık etkisi, yönlü DAG | Nedensellik/tahmin iddiası yok; döngü kontrolü anlaşılır | Öneri; döngülü iş süreçleri keşfi sonrası |
| ADR-05 | İlerleme yalnız projelerde isteğe bağlı | Rutin işler/taleplerde yapay % yok | Öneri; iş türü doğrulaması |
| ADR-06 | Güncellik eşiği 7 gün, tarih Istanbul | Ölçülebilir demo; gerçek güncelleme SLA bilinmiyor | Öneri; V04/V06 |
| ADR-07 | Arşiv; açık aksiyon/pending kararla kapanış engeli | İzlenebilirlik; gerçek iş akışı farklı olabilir | Öneri; V08 |
| ADR-08 | Grafikten önce erişilebilir ilişkisel liste | Daha hızlı MVP; görsel ağ sonraki F-05 | Öneri; kullanıcı tercihi |
| ADR-09 | Dashboard türetilmiş; Power BI entegrasyonu yok | Önceki karar; ADR-14 ile kapsam genişledi | Kısmen superseded |
| ADR-10 | Önce iskelet sonra dikey özellik kartları | Küçük, test edilebilir artışlar | Öneri; kullanıcı her kartı başlatır |
| ADR-11 | Unknown/partial/reviewed veri kapsamı | Eksik bilgi ile ilişki yokluğunu ayırmak | Öneri; kullanıcı terminolojisi |
| ADR-12 | Tek iş başına toplantı/karar ilk sürümde | Basit model; gerçek çoklu ilişki olasılığı | Öneri; V08 |

## Değişiklik şablonu
ADR-ID / tarih / karar / bağlam ve kanıt / alternatifler / artı-eksi / güvenlik ve veri etkisi / onaylayan (varsa) / durum / ilişkili FR ve kart.

## v0.2 kararları
| ID | Karar | Dayanak / durum |
|---|---|---|
| ADR-13 | CORTEX görevlerin tek ana aracı; liste/pano aynı action kaydı | E18 ihtiyaç; veri modeli/görünüm öneri, gerçek geçiş açık |
| ADR-14 | Excel kaynaklı yerel analitik; Power BI runtime yok | E19 ihtiyaç; dosya bazlı aktarım, grafik ve KPI sözleşmesi öneri |
| ADR-15 | ARCA–ORDO–IMAGO üç mantıksal sorumluluk; ayrı servis değil | E20 kullanıcı yönü; mimari öneri |
| ADR-16 | Ana ekran dikkat kuyruğu, portföy, bağlamsal detay ve kaynaklı özet | E20 tasarım hipotezi; V14 ile test |
| ADR-17 | MVP manuel tetiklenen sentetik dosya aktarımı; otomatik refresh F-09 | Güvenlik/kapsam; gerçek mekanizma açık |
| ADR-18 | KPI ölçümü ayrı tablolarda, batch hash ve çakışma reddi | Veri bütünlüğü; formül ve dönem sözleşmesi açık |
| ADR-19 | Önizleme HTML bağımsız; React uygulaması ayrı S1-01 ve devamı | Görsel test; ürün kodu değil |
