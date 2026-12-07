# CORTEX — Kurumsal Yönetim Kokpiti

**Sprint 0 / Project Foundation · v0.2.0 · 2026-12-07**

Durum: geliştirmeye başlangıç için taslak temel; mentörün işlev devri isteğini içerir; kurum onayı alınmış bir ürün şartnamesi değildir. Bu depo henüz çalışan uygulama içermez. Bütün örnek kayıtlar kurgusaldır. Gerçek kurum içi veriler, kişiler, dosyalar, erişim bilgileri ve sistem adresleri bu depoya girilmez.

## Amaç

Yöneticiye sorumluluk alanındaki faaliyetleri tek bir çalışma alanından izleme ve yönetme; dahil olan ve etkilenen paydaşları, iş ilişkilerini, önceki gelişme ve kararları, sonraki aksiyonları gösterme imkânı sağlayan yerel bir prototip. Trello görev yönetimini ve Power BI görselleştirme işlevini CORTEX içinde karşılamayı hedefler; Excel kaynak verisi olarak kalabilir. İlk sürüm sentetik dosya aktarımı ile sınırlandırılmıştır.

## Başlangıç (Windows / Codex)

1. ZIP'i yeni bir klasöre aç. `CORTEX_Sprint0_v0.2` kök klasörünü VS Code veya Codex uygulamasında aç. `AGENTS.md` kökte olmalı.
2. İsteğe bağlı olarak kökte `git init` çalıştır; Git kullanıcı ayarların mevcutsa `git add .` ve `git commit -m "docs: establish CORTEX sprint 0 foundation"` ile başlangıcı kaydet. Kurum içi veri ekleme; uzak depo veya yayınlama yapma.
3. `CODEX_START_PROMPT.md` içindeki komutu Codex'e ver. İlk görev sadece S1-01: çalışan uygulama iskeleti, navigasyon ve sağlık kontrolü. Codex mevcut araçları kontrol eder ve uyumlu sürümleri kilitler. Kurulum için gereken ağ izni gerekiyorsa sen onaylarsın.
4. Codex'in bildirdiği kurulum/çalıştırma komutlarını terminalde uygula. S1-01 kabul kriterlerini kontrol et. Sonraki iş kartı için ayrıca talimat ver.
5. Örnek veri dosyasını istersen şimdiden `python scripts/validate_seed.py` ile doğrula (Python 3 standart kütüphane; paket yükleme gerekmez).

## Okuma haritası

| Dosya | Amaç |
|---|---|
| AGENTS.md | Kod ajanı için bağlayıcı çalışma kuralları |
| CODEX_START_PROMPT.md | İlk görev; yalnızca S1-01 |
| docs/PROJECT_VISION.md | Ürün hedefi, kullanıcı ve değer |
| docs/DISCOVERY.md | Görüşme kanıtları, AS-IS, boşluklar |
| docs/REQUIREMENTS.md | Gereksinimler ve kaynak/kanıt durumu |
| docs/MVP_SCOPE.md | İlk pilot sınırları, senaryolar, TO-BE |
| docs/ARCHITECTURE.md | Önerilen mimari, API, güvenlik |
| docs/DATA_MODEL.md | Kavramsal ve mantıksal model, ilişkiler ve kurallar |
| docs/UI_UX_GUIDELINES.md | Sayfa tasarımı, davranışlar, erişilebilirlik |
| docs/BACKLOG.md | Sıralı, bağımlılıkları tanımlı iş kartları |
| docs/ACCEPTANCE_CRITERIA.md | İş kartlarına ve gereksinimlere bağlı testler |
| docs/ROADMAP.md | Sprint geçiş kapıları ve ölçüm planı |
| docs/DECISION_LOG.md | Önerilen kararlar ve değişiklik kaydı |
| docs/SECURITY.md | Sentetik veri, erişim ve kurumsal geçiş sınırları |
| docs/VALIDATION_LOG.md | Mentörle doğrulama ve açık sorular |
| sample_data/seed.json | Tamamen kurgusal örnek faaliyet ağı |
| scripts/validate_seed.py | Örnek veri yapısı için temel bütünlük kontrolü |

## Belge otoritesi

Güvenlik sınırları her zaman geçerlidir. Gereksinim statüsü ile uygulama önceliği farklı şeylerdir. `REQUIREMENTS.md` ürün kapsamının, `DATA_MODEL.md` veri semantiğinin, `BACKLOG.md` sıra ve görev sınırının, `ACCEPTANCE_CRITERIA.md` teslim kontrollerinin kaynağıdır. Çelişki varsa sessizce çözme; `DECISION_LOG.md` içinde seçenekleri yaz ve kullanıcıya bildir. Bu dosyalar canlı belgeler olup her onaylı değişiklikte güncellenir.

Resmî Codex referansı: https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex (AGENTS.md ve aşamalı geliştirme yaklaşımı için).

## v0.2 başlangıç ve tasarım
- `docs/DESIGN_PHILOSOPHY.md`: ARCA–ORDO–IMAGO uygulanabilir kurallar.
- `docs/ANALYTICS_CONTRACT.md`: sentetik Excel/CSV şeması, KPI, kaynak ve kabul.
- `design/cockpit_preview.html`: bağımsız etkileşimli ana ekran konsepti (tarayıcıda aç; hiçbir kurulum gerektirmez). Uygulama veya kurumsal bağlantı değildir.
- `sample_data/metrics.csv` ve `metric_definitions.json`: kurgusal analitik fixture; Excel'de açılabilir, gerçek şema değildir. `python scripts/validate_metrics.py` doğrular.
- Uygulama iskeleti altı ana rota: Kokpit, Faaliyetler, Görevler, İlişkiler, Kurumsal Hafıza, Analitik. `/actions` görev ekranına karşılık gelir. Veri kaynakları analitik alt görünümüdür.
- v0.1'den geçiş: bu paket dokümantasyon güncellemesidir; mevcut çalışan bir repo varsa dosyaları diff ile birleştir, uygulama kodunu silme veya üzerine yazma. Yeni repo için doğrudan bu paketi kullan.

## v0.2 doğrulama durumu
- Orijinal sentetik seed bütünlük testi ve yeni metrik fixture testi başarılı.
- HTML tasarım prototipi Chromium'da HTML içeriği olarak render edilip temel tıklamalar test edildi: KPI filtreleme, liste sıfırlama, görev durumu, kokpit sayım değişimi, analitik gösterge seçimi ve ilişki ekranı. Dosya URL açılışı bu test ortamının politikası nedeniyle test edilemedi.
- Önizleme yalnız oturum belleği; kalıcı CRUD, Excel parser, yenileme, üretim yetkilendirme veya backend yok. Testler uygulama kabul kriterlerini tamamlamış sayılmaz.
