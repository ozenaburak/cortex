# System Architecture — v0.2, proposed

## Karar
Önce modüler monolit, yerel prototip. Önceki konuşmadaki React + TypeScript, FastAPI ve SQLite yaklaşımını sürdürüyoruz. Vite, SQLAlchemy, Alembic, Pydantic, test araçları benimsenmesi önerilen teknik ayrıntılardır. Kurumsal standart olarak kabul edilmemiştir. S1-01'de kurulu araçlara göre uyumlu sürümler seçilip kilitlenir. React Flow yalnız F-05'te değerlendirilir. PostgreSQL bir geçiş adayıdır, bu sürümde yoktur.

```mermaid
flowchart LR
  U[Yerel kullanıcı] --> F[React + TS / Vite]
  F -->|JSON /api/v1, loopback| A[FastAPI]
  A --> S[Application services: works, relations, memory, tasks, cockpit, imports, analytics]
  S --> R[SQLAlchemy repository + transactions]
  R --> D[(SQLite)]
  M[Alembic migrations] --> D
  X[Sentetik fixture / explicit seed CLI] --> D
```
Runtime dış servis bağımlılığı yok. Excel/CSV parser yalnız sentetik yerel dosya aktarımı kartında eklenir. Vite proxy ile `/api` aynı origin; geliştirme servisleri loopback üzerinde. SPA statik build için yöntem daha sonra belirlenir. SQLite FK her bağlantıda etkin; bir iş değişikliği ve tarihçe kaydı aynı transaction içinde. SQL parametreli; ORM; istemci doğrulaması yalnız UX, sunucu doğrulaması otorite.

## Hedef repo yapısı
```text
frontend/
  src/{app,features,components,lib,types}/
  tests/
backend/
  app/{main.py,api,core,models,schemas,services,repositories}/
  alembic/
  tests/
  pyproject.toml
sample_data/seed.json
scripts/validate_seed.py
docs/
AGENTS.md
README.md
```
Karmaşık pattern zorunlu değil; modülerlik anlaşılır olmalı. API ve data model değişiminde migration + test + doküman eş zamanlı.

## API sözleşmesi (öneri; kart ilerledikçe ayrıntılandır)
Prefix `/api/v1`. JSON. UUID veya tanımlı sentetik string ID (modelde string); üretilen kayıtlar UUID string. Tarihler ISO YYYY-MM-DD, timestamp UTC ISO8601. Liste default limit 50, max 200, offset ≥0, deterministic sort (updated_at desc, id asc). Liste yanıtı `{items,total,limit,offset}`. 201 oluşturma, 200 okuma/değişiklik, 404 yok, 409 bütünlük/iş kuralı, 422 doğrulama, 500 genel hata. Hata yanıtı `{"error":{"code":"...","message":"...","details":[]}}`; FastAPI validation için ortak biçime dönüştür. Trace/log yalnız teknik bilgi, gerçek içerik yok.

| Metot / path | Amaç | Kart |
|---|---|---|
| GET /health | `{status:"ok",mode:"demo"}` | S1-01 |
| GET, POST /works | Liste/oluştur | S2-01 |
| GET, PATCH /works/{id} | Detay/düzenle | S2-01 |
| POST /works/{id}/archive | Arşivle | S2-01 |
| GET /works?status=&q=&owner_id=&priority=&archived=&limit=&offset= | Arama/filtre | S2-02 |
| GET, POST /departments; GET, POST /people | Sentetik referans verisi | S3-01 |
| GET, POST /works/{id}/stakeholders | Paydaş listesi/ekle | S3-01 |
| DELETE /works/{id}/stakeholders/{link_id} | İlişkiyi kaldır, history yaz | S3-01 |
| GET, POST /works/{id}/updates | Gelişmeler | S4-01 |
| GET /works/{id}/history | Kronolojik kayıt | S4-01 |
| GET, POST /works/{id}/meetings | Toplantı | S4-01 |
| GET, POST /works/{id}/decisions; PATCH /decisions/{id} | Kararlar | S4-01 |
| GET /actions; GET, POST /works/{id}/actions; PATCH /actions/{id} | Aksiyon | S5-01 |
| GET, POST /dependencies; DELETE /dependencies/{id} | Bağımlılık | S6-01 |
| GET /works/{id}/impact | Doğrudan ve dolaylı olası ardıllar | S6-01 |
| GET /cockpit | Türetilmiş özet + as_of + freshness_threshold_days | S7-01 |

Liste filtreleri AND; status enum; q Unicode casefold Türkçe I/İ normalizasyonu; archived=false default. API hiçbir zaman bilinmeyen ilerlemeyi 0 ile değiştirmez. `as_of` sunucu saati, testlerde enjekte edilebilir clock. Detay ekranı alt uçları gerektikçe çağırır. Gecikme, freshness ve impact merkezi backend fonksiyonlarıdır; her kart için kabul kriterinde tanımlı.

## Test ve işletim
- Backend pytest: route, service, repository, transaction/foreign key, clock ile sınır tarihleri; geçici DB.
- Frontend Vitest: format, filtre davranışı, hata/boş durum, sayfa navigasyonu; e2e Playwright önerisi S8-01.
- Migration doğrulaması: boş DB upgrade, sentetik seed iki kez çalıştırılınca çoğaltmama; reset açık onaya bağlı.
- README'de Windows PowerShell komutları, lockfile, config ve doğrulama çıktısı. Gizli bilgi yok. `.gitignore` runtime db, .env, venv, node_modules, build, test artifacts.
- Benchmark NFR09 son aşamada 1000 üretilmiş sentetik kayıtla, p95 ve ortam kaydıyla; başarısızsa açık raporlanır.

## Kurumsal geçiş kapısı
Gerçek veri kullanımı için sponsor/onay, mevcut görev ve KPI işlev kapsamı analizi, veri sahibi ve sınıflandırma, resmi API/entegrasyon, ağ/sunucu ve kimlik yönetimi, RBAC, audit/retention, yedekleme, güvenlik testi, bakım sahibi, lisans incelemesi zorunlu. Yerel demo bunları sağlamaz. Bkz SECURITY.md.

## ARCA / ORDO / IMAGO mantıksal sorumlulukları
Tek modüler monolit: ARCA giriş doğrulama, kaynak kaydı, batch aktarım ve tekrar engelleme; ORDO work/task/history/decision/dependency servisleri; IMAGO cockpit ve analytics read modelleri, ileride ayrı scenario servisi. Üç ayrı fiziksel servis oluşturma. SQLite otorite: görev ve aksiyonlar. Excel: dış performans ölçümünün kaynak verisi; aktarılmış ölçümler ve kaynağın zamanı SQLite'ta. Power BI/Trello runtime bağımlılığı yok. Verinin geldiği tarih ile dönem ve rapor oluşturma saati farklı alanlardır. Güncel operasyonel göstergeler DB'den türetilir; dönemsel ölçümler veri aktarımından gelir.

### Yeni API yüzeyi (S5-02 / S7-02 / S7-03)
| Metot ve yol | Sözleşme |
|---|---|
| GET /actions?status=&owner_id=&work_id=&priority= | Aynı görev kaydı için pano/liste filtreleri |
| PATCH /actions/{id} | Durum/öncelik, history ile atomik; klavye ve pano aynı API |
| POST /imports/preview | Sınırlı sentetik .xlsx/.csv multipart; şema ve satır hataları; DB değişmez; kısa süreli token/hash |
| POST /imports/{preview_id}/commit | JSON, açık onay; token geçerliliği; atomik, aynı hash idempotent; kaynak ve zaman kaydı |
| GET /imports | Batch durumları, kaynak adı, zaman, hata ve satır sayısı |
| GET /analytics?metric_id=&period_from=&period_to= | Seriler, kaynak, birim, dönem, yön ve kapsama; null açık |
| GET /analytics/observations | Grafik için kullanılan ham ölçüm satırları, batch referansı |

Aktarım MVP’de kullanıcı tarafından tetiklenir; onaylı kaynaktan otomatik yenileme ayrı F-09. Excel formülleri çalıştırılmaz, makro/dış link yok; güvenli parser ve dosya limitleri SECURITY. Kaynak çakışmasında sessiz overwrite yok. Analitik hedef/gerçekleşme verisini görev ilerleme yüzdesiyle birleştirme.
