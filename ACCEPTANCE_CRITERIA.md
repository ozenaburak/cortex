# Acceptance Criteria — v0.2

Given/When/Then kabul senaryoları. Testler sentetik ve izole. As-of test zamanı 2026-12-07T09:00:00Z (Europe/Istanbul 12:00). Uygulamada gerçek saat; testte sabit clock. Durum: henüz hiçbir uygulama testi çalıştırılmadı.

| AC | Given / When / Then | Test türü | Kart |
|---|---|---|---|
| AC01 | Kurulum tamamlandığında frontend ve API loopback'te açılır; GET health 200 ve demo JSON; bağlantı hatası UI'da görünür | API/UI smoke | S1-01 |
| AC02 | Altı ana navigasyon sayfası klavye ile açılır; URL ve aktif menü doğru; tüm sayfalarda demo etiketi; gerçek veri izlenimi yok | UI | S1-01 |
| AC03 | README Windows komutları, lockfiles, .gitignore; frontend build/typecheck/lint ve test, backend health testi çalışır veya blokajı kaydedilir | build/test | S1-01 |
| AC04 | Boş geçici DB'de migration çalışır; FK zorunluluğu doğrulanır; geçerli temel seed yüklenir | DB integration | S1-02 |
| AC05 | Seed iki kez çalıştırıldığında sabit ID'ler çoğalmaz, kullanıcı değişiklikleri ezilmez; reset otomatik değil | DB integration | S1-02 |
| AC06 | Geçerli iş oluşturulduğunda 201, benzersiz id, kalıcı kayıt; yenileme sonrası aynı | API/UI | S2-01 |
| AC07 | Boş başlık, hatalı enum, geçersiz tarih/yüzde, proje olmayan yüzde, geçersiz FK reddedilir; DB değişmez | API/unit | S2-01 |
| AC08 | Terminal iş arşivlenebilir, aktif iş arşivlenemez (409); geçmiş korunur; aktif listeye girmez; değişiklik history atomik | API/DB | S2-01 |
| AC09 | Türkçe arama (İş/iş), çoklu filtre AND, pagination total doğru; sıfır sonuç ayrı boş durum | API/UI | S2-02 |
| AC10 | As-of tarihiyle due dün → gecikmiş; bugün → değil; null → bilinmiyor. Son güncelleme tam 7 gün → eski değil; 8 gün → eski; null ayrı | unit/UI | S2-02 |
| AC11 | Bir işe kişi ve birim farklı satırlarda eklenir; XOR ihlali, duplicate role reddedilir; aynı kişiye farklı rol mümkün | API/DB | S3-01 |
| AC12 | Dahil/etkilenen ayrımı görünür; unknown boş liste ≠ etki yok; reviewed boş liste tanımlı ilişki yok; silme history + partial | API/UI | S3-01 |
| AC13 | Yeni gelişme olay tarihiyle geçmişe eklenir; anlamlı güncelleme freshness'i yeniler; salt okuma değiştirmez; kayıt yeniden yüklemede korunur | API/UI | S4-01 |
| AC14 | Toplantı ve karar bağlanır; farklı işe ait meeting FK reddedilir; pending/final durum ve decided_at doğrulanır | API/DB | S4-01 |
| AC15 | Pending karar varken iş kapatma/iptal/arşiv 409; karar sonuçlandırılınca diğer kurallar uygunsa geçer; history doğru | API | S4-01 |
| AC16 | Birden fazla aksiyon eklenir, sorumlu/tarih gösterilir; açık ve geçmiş tarih gecikmiş; tamamlanınca sayımdan çıkar | API/UI | S5-01 |
| AC17 | Açık aksiyonlu iş kapatılamaz/iptal/arşivlenemez; terminal işe yeni açık aksiyon eklenemez; durum değişimi transaction | API/DB | S5-01 |
| AC18 | Tarih/sorumlu eksikse açıkça görünür; completion timestamp kuralı ve yeniden yükleme test edilir | API/UI | S5-01 |
| AC19 | A→B→C eklenir; C→A, A→A ve duplicate 409; DB tutarlı | API/DB | S6-01 |
| AC20 | A impact doğrudan B, dolaylı C; duplicate yok; terminal düğüm üzerinden geçiş yok; bilinmeyen ağ kesin etkisiz denmez | API/UI | S6-01 |
| AC21 | Tam sentetik fixture ile as_of sabit: aktif 4, gecikmiş iş 1, bekleyen karar 1, eski kayıt 1, güncellemesi bilinmeyen 1, gecikmiş aksiyon 1; metrik tıklaması aynı filtreyi açar | API/UI | S7-01 |
| AC22 | Gecikmiş aksiyon kapatıldığında ve iş güncellendiğinde yeni metrikler DB'den hesaplanır; sabit/hardcoded KPI yok, hata/empty ayrı | API/UI | S7-01 |
| AC23 | UC01–11 uçtan uca: arama→detay→gelişme→aksiyon→bağımlılık→yenileme; terminal arşiv filtre; demo etiketi kalıcı | E2E/manual | S8-01 |
| AC24 | 1000 sentetik iş benchmark p95 raporu; klavye/kontrast/responsive smoke; ağ runtime dış erişim yok; gerçek veri/secret taraması | benchmark/security/UI | S8-01 |
| AC25 | Kullanıcı demo senaryolarını inceler; mentörün geri bildirimi varsa kayıt; onay yoksa 'bekliyor' olarak raporlanır | human validation | S8-01 |

Not: S2-01 kapanış kuralları ilgili alt tablolar henüz yokken temel durum kontrolüyle başlar; S4-01 ve S5-01'de engeller tamamlanır. AC21 fixture tüm modüller hazır olduğunda test edilir. Teknik kabul kurumsal pilot izinleri yerine geçmez.

## v0.2 ilave kabul testleri (henüz uygulama testi yapılmadı)
| AC | Given / When / Then | Test türü | Kart |
|---|---|---|---|
| AC26 | Görev liste/panoda aynı ID, öncelik, durum ve tarih ile görünür; durum değişimi her iki görünümde kalıcıdır | UI/API | S5-02 |
| AC27 | Klavye ile durum değiştirilir; geçersiz geçiş ve terminal işte açık görev reddedilir; history atomik | UI/DB | S5-02 |
| AC28 | Sentetik CSV ve XLSX eşdeğer veriyi verir; önizleme DB yazmaz; açık commit sonrası batch, satır kaynakları ve ölçümler saklanır | API/DB | S7-02 |
| AC29 | Bilinmeyen metric, NaN, geçersiz dönem, formül, aşırı boyut, çakışan gözlem reddedilir; yarım kayıt kalmaz | unit/API | S7-02 |
| AC30 | Aynı SHA256 ile tekrar commit satır çoğaltmaz; son başarısız deneme son başarılı verinin üstüne yazmaz | DB/API | S7-02 |
| AC31 | Dönem/gösterge filtreleri grafik ve tabloya aynı uygulanır; null boşluk, 0 değer; yüzde sapması pp; yön anlamlı | unit/UI | S7-03 |
| AC32 | Grafik her değeri ilgili ölçüm satırı ve batch'e kadar izler; tarih, kaynak ve son başarılı aktarım görünür | UI | S7-03 |
| AC33 | Grafik ve görev işlevleri internet, Trello veya Power BI olmadan çalışır; analitik kaynak yoksa açık boş durum | E2E | S7-03 |
| AC34 | Dikkat kuyruğu sıralaması engel/gecikme/karar/güncellik gerekçesini gösterir; aynı iş birden çok sinyalle yalnız bir satır; filtre ve detay aynı veri | UI/API | S7-01 |
| AC35 | Seçili iş geçmişi, güncel durum, sonraki görev ve olası etkiyi aynı ekranda gösterir; eksik ilişki açık, boş değil; 1280 px ve klavye smoke | UI | S7-01 |
| AC36 | UC08–11 uçtan uca; örnek Excel aktarımından grafik ve göreve geçiş; kullanıcı prototip ile gerçek veri farkını anlar | E2E/human | S8-01 |
