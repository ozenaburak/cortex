# Codex başlangıç komutu — S1-01

Aşağıdaki metni proje kök klasörü açıkken Codex'e gönder. İlk görevden sonra çıktıyı değerlendir; başka kartları otomatik başlatma.

---

Bu repo CORTEX Kurumsal Yönetim Kokpiti projesinin Sprint 0 dokümantasyonudur. Kök `AGENTS.md` kurallarına uy. README, `docs/DESIGN_PHILOSOPHY.md` ve `docs/BACKLOG.md` içindeki **S1-01** kartını, ilgili `docs/ARCHITECTURE.md`, `docs/UI_UX_GUIDELINES.md`, `docs/SECURITY.md` ve `docs/ACCEPTANCE_CRITERIA.md` bölümlerini incele. Kanıt durumları ürün onayı değildir.

Amacın yalnızca çalışan ve test edilebilir **uygulama iskeletini** kurmak. Önce mevcut dosyaları ve yerel Python/Node/npm/Git sürümlerini kontrol et; uyumlu sürümleri seç, kurulum/çalıştırma komutlarını ve planı belirt. Kullanıcının mevcut değişikliklerini koru. Ağ/kurulum izni gerekirse güvenlik kurallarına uygun şekilde kullanıcıya bildir; izinsiz dış servis veya kurumsal veri kullanma.

- React + TypeScript + Vite ile `frontend/` oluştur. Uygulama Türkçe, masaüstü öncelikli, sade ve klavye erişilebilir olsun. Sol navigasyon: Kokpit, Faaliyetler, Görevler, İlişkiler, Kurumsal Hafıza, Analitik. `design/cockpit_preview.html` ve UI rehberi görsel referanstır; kokpit iskeleti dikkat kuyruğu/portföy/bağlamsal detay/analitik bölgelerini boş, açıkça geliştirilmemiş olarak gösterebilir. HTML demodaki sayıları çalışan API verisiymiş gibi taşımayacaksın. Yönlendirmeler çalışsın; henüz geliştirilmemiş sayfalar net bir boş durum göstersin, sahte canlı KPI gösterme. Başlıkta kalıcı `DEMO · SENTETİK VERİ` etiketi kullan. Başlangıç tasarım sistemi ve responsive düzeni kur.
- FastAPI ile `backend/` oluştur; `GET /api/v1/health` 200 ve `{"status":"ok","mode":"demo"}` döndürsün. Frontend'de sağlık kontrolünün başarı/hata durumunu göster. Vite dev proxy ile aynı origin üzerinden `/api` çağrısını tercih et. Her iki servis yalnızca loopback üzerinde çalışsın. Dış servis, veri bağlantısı ve auth ekleme.
- Temel frontend testi (navigasyon/etiket) ve backend testi (health), lint/typecheck/build komutları, sürüm kilitleri ve `.gitignore` kurallarını oluştur. Kurulum komutlarını Windows PowerShell için README'ye ekle. `.env.example` gerekiyorsa yalnızca güvenli, sentetik yerel varsayılanlar içersin. Örnek veri dosyalarına dokunma; veri tabanı ve CRUD **S1-02/S2-01** kapsamındadır.
- Çalıştırılabilir testleri çalıştır; doğrulanamayanları açıkça belirt. S1-01 kabul kriterlerine göre sonuç raporu üret: değişen dosyalar, komutlar, başarı/başarısızlıklar, sınırlamalar, nasıl çalıştırılır, önerilen sonraki kart. README ve karar kaydını yalnızca gerçek değişikliklerle güncelle.

İlk görev bitince dur. Bütün platformu tek seferde geliştirme. Git push/commit, yayınlama, gerçek veri, yapay zekâ, dış sistem bağlantıları, kullanıcı yönetimi, ileri analiz ve diğer backlog kartları bu görevin dışındadır.

---

v0.2 notu: görev işlevi CORTEX'e ait (S5-02 liste/pano), analitik de yereldir (S7-02 Excel/CSV aktarımı; S7-03 grafik ve filtre). Bu ilk görevde bu işlevleri kodlama. ARCA–ORDO–IMAGO kontrolünü sonuç raporuna ekle. Mevcut çalışan repo varsa önce diff ve durumu incele; yıkıcı yeniden kurulum yapma.
