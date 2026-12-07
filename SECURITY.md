# Security & Data Governance — prototip sınırı

## Zorunlu kurallar
- Tüm kayıtlar, metinler, kişi/birim adları ve tarihler kurgusal. Kurum logosu, gerçek iç dosya, proje adı, e-posta, ekran görüntüsü, gerçek isim, sistem adresi, kişisel veri, kimlik bilgisi, gizli şema veya erişim anahtarı yok. Paylaşımına izin verilmiş genel ihtiyaç notları dahi yalnız gerekli ölçüde. Gerçek içerik 'anonimleştirilmiş' olsa bile yetki olmadan aktarılamaz.
- Codex'in yerel klasörle çalışması model işlemesinin bütünüyle yerel olduğu anlamına gelmez. Kurum izin vermedikçe bu araçlara hiçbir iç bilgi iletilmez. Demo yalnız kurgusal veriyle, izinli cihaz/ortamda.
- Loopback 127.0.0.1, ağdan yayınlama yok, public URL/tunnel yok, telemetry yok, dış AI/API çağrısı yok. Kurulum bağımlılıkları için gereken registry erişimi kullanıcı iznine tabi; runtime internet gerektirmez.
- Yerel demo tek kullanıcı ve auth yok. Bu bir güvenlik garantisi değil; gerçek veri girmeye uygun değildir. Yerel erişimi olan kişiler DB'ye erişebilir. İstemci güvenilir sayılmaz; API doğrular.
- Keyfi dosya yükleme yok; S7-02 yalnız sentetik Excel/CSV aktarımını destekler. E-posta okuma yok, gerçek entegrasyon yok; DB/log/test dosyalarında secret yok. Git remote'a push yok. `.env`, runtime DB, loglar, cache, node_modules ve venv dışlanır.
- No hardcoded credentials, no unsafe HTML rendering, parameterized database access, input size limits, explicit transactions, meaningful errors without stack trace in UI. State-changing requests only JSON with application/json (except explicitly designed no-body action and the S7-02 preview multipart endpoint, which must not mutate the DB), origin validation for browser mutations when Origin present; dev proxy allowed origin(s) documented, no wildcard CORS. No arbitrary URL fetch.
- Sentetik actor history kayıtları uygulama seviyesinde izlenebilirliktir; kurumsal immutable audit değildir. Reset/temizleme için açık onay. Bağımlılıklar kilitlenir ve lisans/uyarılar gözden geçirilir.

## Üretim/pilot gerçek veri geçişi (henüz onay yok)
| Kapı | Gerekli kanıt |
|---|---|
| Yetki | Sponsor, BT/bilgi güvenliği ve ilgili veri sahiplerinin yazılı onayı |
| Veri sınıflandırması | Veri türleri, erişim grupları, paylaşım/retention politikaları, veri minimizasyonu |
| Kimlik | Kurumsal SSO, sunucu tarafı RBAC, least privilege, erişim testleri |
| Entegrasyon | Yetkili API, kaynak sistem sahipliği, sync yönü, çatışma ve hata yönetimi |
| Altyapı | Onaylı barındırma, şifreleme, ağ ve secret yönetimi |
| Audit | Değiştirilemez kayıt gereksinimi, saklama, denetim erişimi |
| İşletim | Yedek/geri yükleme testi, olay yönetimi, patching, bakım sahibi ve SLA |
| Kabul | Güvenlik ve kullanıcı kabul testi; lisans/tedarik incelemesi |

Bu koşullar sağlanmadan gerçek sisteme bağlanma, dağıtım veya canlı veri yok. Bu belge resmî kurum politikası değil, prototipin güvenlik tasarım notudur.

## Sentetik Excel/CSV giriş sınırı (S7-02)
Yalnız kullanıcı tarafından sentetik olduğu açıkça onaylanmış yerel örnek dosya; gerçek veri tespiti garanti edilemez. Demo açıkça etiketlenir. .xlsx/.csv allowlist, dosya imzası/şema kontrolü, en fazla 5 MB sıkıştırılmış / 25 MB açılmış ve 10.000 satır (öneri); arşiv bombası ve path traversal önleme; XML dış varlıklar/dış bağlantılar, makrolar, formül değerlendirmesi, uzak URL çekme yok. Formül hücresi reddedilir; CSV formül benzeri metin çalıştırılmaz. Önizleme kısa süreli, geçici dosya güvenli silinir, kaynak adı sanitize edilir, tam yol/log yok. Başarılı commit atomik, hash idempotent, hata detayları hassas içerik kopyalamaz. Yetkili kurumsal dosya otomasyonu ve gerçek kaynak bağlantısı bu prototipte yok.
