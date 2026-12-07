# Data Model — v0.2

## Kavramsal ER
```mermaid
erDiagram
  DEPARTMENT ||--o{ PERSON : contains
  PERSON o|--o{ WORK_ITEM : owns
  WORK_ITEM ||--o{ STAKEHOLDER : has
  PERSON o|--o{ STAKEHOLDER : participant
  DEPARTMENT o|--o{ STAKEHOLDER : participant
  WORK_ITEM ||--o{ ACTION : has
  PERSON o|--o{ ACTION : owns
  WORK_ITEM ||--o{ WORK_UPDATE : records
  WORK_ITEM ||--o{ MEETING : records
  WORK_ITEM ||--o{ DECISION : relates
  MEETING o|--o{ DECISION : produces
  WORK_ITEM ||--o{ DEPENDENCY : predecessor
  WORK_ITEM ||--o{ DEPENDENCY : successor
  WORK_ITEM ||--o{ HISTORY_EVENT : audit
```
Bir paydaş satırında kişi veya birimden tam biri vardır (XOR). Toplantı ve karar ilk MVP'de tek iş merkezlidir; çoklu işe bağlama keşif sonrası. Stratejik hedef/doküman tabloları genişletme adayıdır; başlangıçta zorunlu değildir. Bir faaliyet birden çok aksiyona, birden çok role ve birden çok ilişkiye sahip olabilir.

## Mantıksal şema
Tüm `id` alanları string PK, kurgusal seed ID'leri sabit; yeni ID UUID. Aksi belirtilmedikçe metin alanları trim, boş string kabul etmez; `?` nullable. `created_at`, `updated_at` UTC timestamp tüm değişebilir tablolarda; fixture bunların çoğunu yükleyiciye bırakan giriş DTO'sudur. İsimler öneridir. SQLite FK `RESTRICT`; hard delete yok (stakeholder/dependency bağlantıları tarihçe ile kaldırılabilir).

| Tablo | Alanlar (PK hariç) | Kurallar |
|---|---|---|
| departments | name | unique; sentetik |
| people | display_name, department_id FK | isim benzersiz olmak zorunda değil; departman zorunlu |
| work_items | title, description?, type, status, priority, owner_id? FK, due_date?, started_on?, progress_pct?, stakeholder_state, dependency_state, last_business_update_at?, source_label?, archived_at?, completed_at? | type: project/routine/request/other; status: new/in_progress/waiting/blocked/completed/cancelled; priority: low/normal/high/critical; pct 0–100 nullable, yalnız project; due>=started if both; title max 160; archived/completed timestamp kuralları aşağıda |
| stakeholders | work_id FK, person_id? FK, department_id? FK, role | XOR person/department; role: responsible/contributor/decision_maker/impacted/informed; unique role per subject per work (partial unique indexes) |
| actions | work_id FK, title, description?, owner_id? FK, due_date?, status, completed_at? | status open/in_progress/completed/cancelled; tamamlanınca timestamp; tarih/owner eksikse görünür |
| work_updates | work_id FK, body, occurred_at, actor_label | ekleme odaklı; body max 4000; tarih future değil |
| meetings | work_id FK, title, occurred_at, notes? | gerçek not yok; sentetik metin; occurred_at future değil |
| decisions | work_id FK, meeting_id? FK, title, status, rationale?, decided_at?, owner_id? FK | pending/approved/rejected; decided_at yalnız final durumlarda ve zorunlu; meeting aynı işe ait; final kararın düzeltilmesi history'li |
| dependencies | predecessor_id FK, successor_id FK, note? | unique yönlü pair; self edge/döngü yok; edge = öncül iş ardılı engelleyebilir/etkileyebilir, plan tahmini değil |
| history_events | work_id FK, event_type, event_at, actor_label, summary, entity_id? | append-only uygulama davranışı; gerçek değiştirilemez audit garantisi yok; sentetik actor; sıralama event_at,id desc |

## Semantik kurallar (tek kaynak)
- `status` kullanıcının iş durumu; `overdue` türetilir. Aktif = archived_at null ve status not in completed,cancelled. Gecikmiş = aktif ve due_date < bugün (Europe/Istanbul); bugün vadesi dolan gecikmiş değil. Eksik due_date = tarih bilinmiyor, overdue=false. Aksiyon aynı mantıkla open/in_progress ve iş arşivli değilken kokpitte sayılır; tamamlanmış/iptal edilmiş işlerin açık aksiyonları kapatma kuralı nedeniyle bulunmamalı.
- `waiting` = bekliyor; `blocked` = engelli. Bekleyen karar sayısı yalnız pending decision ve aktif parent; iş status otomatik değişmez. Karar veya aksiyon kapatma işin otomatik tamamlanması değildir.
- İş tamamla/iptal/arşiv: açık aksiyon veya pending karar varsa kapatma/iptal/arşiv 409; kullanıcı önce kapatır/iptal eder veya kararı sonuçlandırır. Arşiv sadece completed/cancelled, timestamp saklanır; history korunur. Arşivden çıkarma/yeniden açma ilk MVP dışı. `completed_at` sadece completed durumunda zorunlu; cancelled durumunda null. Seed'de geçiş geçmişi kurgusal; gerçek denetim kayıtları değildir.
- `last_business_update_at` yalnız anlamlı iş güncellemesi (status, progress, açıklama veya yeni work_update; ilk oluşturma) ile set edilir. Salt görüntüleme, arka plan DB timestamp, ilişki ekleme tarihi freshness'i değiştirmez. Eksik timestamp ayrı 'Güncelleme bilinmiyor'. Aktif işte yerel tarih farkı > 7 gün ise eski kayıt (öneri); 7 gün tam eşikte eski değildir. Eşik tek konfigürasyondan gelir ve gösterilir.
- `stakeholder_state` ve `dependency_state` = unknown/partial/reviewed. Varsayılan unknown. Kayıt eklenince unknown→partial; reviewed yalnız kullanıcı açıkça işaretler. Boş liste unknown ise 'bilinmiyor', reviewed ise 'tanımlı ilişki yok'. Silme sonrası reviewed durumu partial'a düşürülür. Bilgi kaynağı ve son inceleme ileride genişletilebilir.
- İş sahibi `owner_id` birincil takip sorumlusu, stakeholder role'leri ile aynı şey değil; owner ayrı görünür. Bir kişi hem katkı sağlayan hem etkilenen olabilir; iki role izin verilir. Etkilenen roller otomatik çıkarılmaz.
- Bağımlılık yönü daima predecessor → successor; ardıl etkilenebilir. Eklerken DFS ile successor'dan predecessor'a mevcut yol varsa 409; self-link ve duplicate 409. Impact: aktif doğrudan ve transitif ardıllar, BFS/visited ile unique; arşivli/terminal düğümler üzerinden geçiş yapılmaz (MVP önerisi, geçmiş edge'ler saklanır). Ayrı listeler: direct ve indirect (direct varsa tekrar indirect'te yok). Yalnızca kaydedilen ilişkiler; 'olası etki', kesin nedensellik veya tahmin değil. Boş ağ + unknown state = çıkarım yok, 'bağımlılıklar doğrulanmadı'.
- `progress_pct` sadece proje için isteğe bağlı, ölçüm tanımı gerçek sistem için keşfedilecek. Yüzde 0 geçerlidir; null = belirtilmedi. Diğer işlerde sayı gösterme. Toplam proje ilerlemesi/kurumsal KPI hesaplanmaz.
- Tarihçe ile iş mutasyonu aynı transaction. Gelişme ve toplantı notları olay zamanıyla, kararlar karar tarihiyle, audit event değişiklik zamanı ile gösterilir; ikisi ayrı etiketlenir. Varsayılan demo aktörü `Demo Kullanıcı`. Notlar düz metin olarak render edilir.
- Arama Türkçe I/İ dönüşümü ile case-insensitive; normalizasyon sunucu ve testlerde tanımlanır. Tarih filtreleri ISO; gösterim Türkçe. Liste sayımı tüm eşleşen aktif kayıtlar üzerinden, sayfalama sonrası değil.

## Seed yükleyici sözleşmesi
`sample_data/seed.json` giriş fixture'ı, as_of sabit senaryo zamanı; `created_at/updated_at` eksik alanları loader `as_of` ile doldurur; `null` business update korunur. Yükleme yalnız boş demo DB veya aynı sabit ID'ler için idempotent no-op; mevcut kullanıcı düzenlemeleri üzerine yazılmaz. Farklı fixture sürümü için reset kullanıcı onayı ister. Testler `as_of` clock kullanır; uygulama gerçek yerel tarih üzerinden işler. Bu paketteki Python script sadece fixture doğrular, DB'ye yüklemez.

## Açık model kararları
İş tipleri, üst-alt iş hiyerarşisi, gerçek organizasyon yapısı, veri kaynak kimliği, çoklu toplantı ilişkisi, KPI metodolojisi, iş kapanışı ve ownership kuralları henüz doğrulanmadı. Bunlar VALIDATION_LOG içindeki V kayıtlarıyla izlenir. Değişiklikler migration ile yapılır.

## v0.2 model uzantısı (öneri, migration yalnız ilgili kartlarda)
| Tablo / alan | Veri yapısı | Kurallar |
|---|---|---|
| actions.priority | low/normal/high/critical default normal | S5-02; görev ve aksiyon aynı varlık, ayrı kopya yok; iş FK korunur |
| import_batches | id, source_label, content_sha256 unique, schema_version, imported_at, row_count | S7-02; yalnız başarılı atomik commit; hata önizlemede raporlanır; kaynak yolu/secret saklanmaz |
| metric_definitions | id, label, unit, direction (higher/lower), aggregation (none/sum/weighted_ratio), description | S7-02; yalnız sentetik tanımlar; MVP aggregation=none, dönemler ayrı |
| metric_observations | id, metric_id FK, period_start, period_end, target?, actual?, batch_id FK, source_row, observed_at? | unique(metric_id,period_start,period_end), period_end>=start; unit definition'dan; en az biri dolu; 0 geçerli; çakışan dönem reddi (düzeltme gelecekte açık onay ve revision ile) |

Demo CSV kolonları: metric_id,period_start,period_end,target,actual,observed_at. Decimal/finite sayılar, ISO gün ve UTC timestamp; boş değer null. Birim/yön tanım dosyasında. `metric_id` bilinmiyorsa reddet. Tarih dilimleri karıştırılmaz. Yüzde metriğinde 0–100; farklı birimleri tek toplamda gösterme. Hedef farkı actual-target (aynı birim; yüzde için pp), başarı yönü direction ile; oran yalnız anlamlı hedef sıfır değilse ve yön yüksekse. `imported_at` = çekme zamanı değil veri ölçüm zamanı; en son successful batch, period_end ve observed_at ayrı gösterilir. Kayıtlı `history_events` tablosu olay izi; mevcut tablo korunur, tam event sourcing yok. Excel görev durumu üzerine yazmaz. F-10 senaryoları ayrı kopya/hesap, operasyonel tablolara yazılmaz.
