# Product Backlog — v0.2

Durum: tüm geliştirme kartları **Ready for prototype only / Planned**; mentör onayı yok. S1-01 ilk yetkilendirilmiş adaydır; her sonraki kart kullanıcı talimatıyla başlatılır. AC kodları ACCEPTANCE_CRITERIA.md'de. Bağımlılık tamamlanmadan sonraki kart başlatılmaz. Story point/süre tahmini henüz yok; keşif ve kapasite bilinmiyor.

| Kart | Kullanıcı değeri / teslim | FR/NFR | Önkoşul | AC | Durum |
|---|---|---|---|---|---|
| S1-01 | Yerel frontend/backend iskeleti, 6 ana rota, health, demo etiketi, temel test | NFR01,02,06 | Sprint 0 | AC01–03 | Planlandı; ilk iş |
| S1-02 | Temel ORM/migration, work_items + person/department, seed CLI (diğer tablolar ilgili kartlarda), test DB | NFR05,06 | S1-01 | AC04–05 | Planlandı |
| S2-01 | Faaliyet CRUD + arşiv, alan doğrulama, durable storage, temel history tablosu; ileride kapatma engelleri | FR01–03,NFR04,05 | S1-02 | AC06–08 | Planlandı |
| S2-02 | Arama, filtre, sayfalama, tarih/güncellik gösterimi | FR03,10,NFR10,12 | S2-01 | AC09–10 | Planlandı |
| S3-01 | Kişi/birim dizini, paydaş ilişkileri ve rolleri, review state | FR04–05 | S2-02 | AC11–12 | Planlandı |
| S4-01 | Gelişme, toplantı, karar, history, karar kapanış engeli | FR07–08,NFR04 | S3-01 | AC13–15 | Planlandı |
| S5-01 | Görev/aksiyon CRUD durum geçişleri, gecikme, iş kapanış engeli | FR06,09 | S4-01 | AC16–18 | Planlandı |
| S5-02 | Görev listesi ve Kanban, öncelik ve klavye durum geçişi | FR22,NFR15 | S5-01 | AC26–27 | Planlandı |
| S6-01 | Yönlü bağımlılıklar, döngü kontrolü ve olası etki listesi | FR11 | S5-02 | AC19–20 | Planlandı |
| S7-01 | Dinamik yönetici kokpiti, metrik ve drill-down | FR12,25,NFR10,16 | S6-01 | AC21–22, AC34–35 | Planlandı |
| S7-02 | Sentetik Excel/CSV aktarımı ve kaynak kayıtları | FR15,24,NFR13,14 | S7-01 | AC28–30 | Planlandı |
| S7-03 | Yerel Analytics: hedef/gerçekleşme, trend, filtre, kaynak ve drilldown | FR16,23,NFR13 | S7-02 | AC31–33 | Planlandı |
| S8-01 | E2E, fixture tamamı, UX/performans kontrolü, mentör pilot senaryosu | NFR01–16 | S7-03 | AC23–25, AC36 | Planlandı |

S1-02 temel seed kapsamı yalnız departments, people, work_items; tam fixture bütün modüller hazır olduğunda S8-01'de yüklenir. Seed idempotence korunur. History tablosu S2-01'de eklenir. Daha önce oluşturulan kayıtların ilk history kaydı migration ile uydurulmaz; demo seed olayları ayrı sentetik olarak etiketlenir.

## Sonraki ürün adayları (MVP dışında)
| Kart | Özellik | FR | Başlatma koşulu |
|---|---|---|---|
| F-01 | Doküman referansları, yükleme yok | FR13 | Kullanıcı gereksinimi doğrulansın |
| F-02 | Hatırlatma | FR14 | Kanal, alıcı, izin, kurallar |
| F-03 | İleri Excel eşleme ve düzeltme sürümleri | FR15,24 | S7-02 ve ihtiyaç doğrulaması |
| F-04 | Emekli: Power BI besleme yerine yerel analitik | FR16 | S7-03 ile değiştirildi |
| F-05 | Görsel ağ / React Flow | FR17 | Liste UX ile pilot, değer doğrulama |
| F-06 | Kurallı yönetici özeti | FR18 | Yönetim bilgi talebi doğrulansın |
| F-07 | E-posta talep aktarımı keşfi | FR19 | Resmî API, yetki ve kaynak sahipliği |
| F-08 | Yapay zekâ destekli arama | FR20 | Onaylı altyapı, güvenlik ve kalite testi |
| F-09 | Onaylı kaynak yenileme otomasyonu | FR26 | Veri sahipliği, yenileme ve izinler |
| F-10 | İzole what-if simülasyonu | FR27 | Doğrulanmış bağımlılık, süre ve tampon verisi |
| GATE-PROD | Çok kullanıcı, SSO/RBAC, kurumsal deployment | FR21 | SECURITY.md üretim kapısı, sponsor, BT onayı |

## Definition of ready / done
Ready: ilgili gereksinim ve varsayım belli, bağımlılıklar sağlanmış, güvenlik sınırı açık, AC yazılı. Done: test kanıtı, işlevsel demo, README/karar kaydı güncel, kalan risk bildirildi; insan kabulü ayrı. Bir test çalışmadıysa 'blocked' kaydı, başarı olarak sayılmaz.

## İlerleme günlüğü
- 2026-12-07: Sprint 0 dokümanları oluşturuldu. Uygulama kodu yok. İlk kart S1-01. Kullanıcı geliştirme çıktısını incelemeden sonraki kart başlamaz.

- v0.2: S5-02, S7-02, S7-03 ve yeni AC'ler planlandı. S7-01 ana ekran tasarımını `design/cockpit_preview.html` ve UI rehberi belirler; AC34–35 de S7-01 içindir. S8-01 UC01–11 ve AC36'yı içerir. S1-01 sadece iskelet; HTML konsepti doğrudan üretim kodu sayılmaz.
