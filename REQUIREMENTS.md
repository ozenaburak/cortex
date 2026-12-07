# Requirements Specification — v0.2

Bu belge ilk gereksinim tabanıdır; onaylanmış SRS değildir. **D:** ifade edilmiş ihtiyaç (E00 veya görüşme bulgusu ile doğrudan desteklenir; ayrıntı onayı yok). **V:** varsayım/türetilmiş ürün çözümü. **A:** açık, keşif gerekiyor. **G:** prototip güvenlik sınırı. MoSCoW önceliği öneridir, kanıt statüsü değildir. Must = önerilen yerel MVP, Should = sonraki sürüm, Could = daha sonra değerlendirilebilir, Won't = bu prototipte yok. E/P referansları DISCOVERY.md'dedir. FR numaraları korunmuştur. E18–E19 işlev devrini destekler; ekran, formül ve entegrasyon ayrıntıları V/A olarak kalır.

## İş ve kullanıcı gereksinimleri
| ID | Gereksinim | Kanıt/statü | Başarı göstergesi |
|---|---|---|---|
| BR01 | İşleri bütünleşik görünür ve yönetilebilir kılmak | E00,E02,E05 / D | Güncel kayıtlı aktif iş oranı |
| BR02 | Kimlerin dahil ve etkilendiğini ayırt etmek | E00,E07 / D | Paydaş kapsamı |
| BR03 | Önceki çalışmalara/kararlara ve sonraki adımlara erişmek | E00,E09,E10 / D | Geçmiş bulma süresi |
| BR04 | Bağımlılıkların olası etkilerini göstermek | E08,E00 / D | Bağımlılık senaryosu kabul testi |
| BR05 | Tekrarlı manuel işi azaltmak | E00,E02 / D | Çift kayıt sayısı, raporlama süresi (ölçülecek) |
| UR01 | Yönetici aktif işleri tek yerden görür ve yönetir | BR01 / D | Liste ve detay senaryosu |
| UR02 | Yönetici bir işin paydaşlarını, geçmişini, kararlarını, aksiyonlarını inceler | BR02,BR03 / D | Detay senaryosu |
| UR03 | Yönetici geciken işin olası etkilerini inceler | BR04 / V | Yönlü ilişki sorgusu |
| UR04 | Kullanıcı kapsamı ve güncelleme sorumluluğu | E14,E05 / A | Mentör doğrulaması |

## Fonksiyonel gereksinimler
| ID | Sistem davranışı / kabul özeti | İz | Statü | Öncelik | Kart |
|---|---|---|---|---|---|
| FR01 | Tekil faaliyet kimliğiyle merkezi envanter, arşiv ayrımı | BR01,P01 | V | Must | S2-01 |
| FR02 | İş oluştur, düzenle, arşivle; hatalı alanı reddet | BR01,P03 | V | Must | S2-01 |
| FR03 | Durum, son iş güncellemesi, kaynak ve eksik veri göster | BR01,P02,P08 | D | Must | S2-01,S2-02 |
| FR04 | İşe kişi/birim ve rol ata; tekrarları engelle | BR02,P04 | D | Must | S3-01 |
| FR05 | Dahil ve etkilenen rolleri ayrı göster; bilinmeyeni açıkça işaretle | BR02,P04 | D | Must | S3-01 |
| FR06 | Bir işe birden fazla aksiyon, sorumlu, tarih ve durum bağla | BR03,P07 | V | Must | S5-01 |
| FR07 | İş gelişmelerini ve değişiklik geçmişini tarih sırasıyla göster | BR03,P06 | D | Must | S4-01 |
| FR08 | Toplantı ve kararları işlerle ilişkilendir; bekleyen karar ayrı | BR03,P06,P07 | V | Must | S4-01 |
| FR09 | Açık ve tarihi geçmiş aksiyon/işleri gecikmiş göster; eksik tarih ayrı | BR01,P02 | V | Must | S5-01 |
| FR10 | Türkçe arama, durum/öncelik/sorumlu filtreleri, arşiv filtresi | BR01,P01 | V | Must | S2-02 |
| FR11 | Yönlü öncül→ardıl ilişkileri kaydet; döngüyü önle; olası etkilenenleri listele | BR04,P05 | V | Must | S6-01 |
| FR12 | Türetilmiş aktif/gecikmiş/bekleyen karar/gecikmiş görev sayıları ve eski/bilinmeyen kayıt işaretleri, tıklanabilir filtreler | BR01,P02,P08 | V | Must | S7-01 |
| FR13 | Kurgusal doküman referanslarını iş/kararla bağla; dosya yükleme yok | BR03,P06 | V | Should | F-01 |
| FR14 | Otomatik bildirim/hatırlatma; kanal ve kurallar onaylanmalı | P03,P07 | A | Should | F-02 |
| FR15 | Ön izlemeli, doğrulamalı sentetik Excel/CSV içe aktarımı; açık onay ve tekrar kontrolü | E19,P01,P03 | V | Must | S7-02 |
| FR16 | CORTEX içinde Excel kaynaklı performans verisini grafik ve tablo olarak sun; Power BI gerektirme | E19,P08,P09 | D | Must | S7-03 |
| FR17 | İlişki ağı görseli; ilk MVP'de erişilebilir liste yeterli | BR02,BR04 | V | Should | F-05 |
| FR18 | Kaynaklı otomatik yönetim özeti (önce kurallı) | P03,E11 | A | Could | F-06 |
| FR19 | E-postadan otomatik iş kaydı ve onay | P03,E12 | A | Could | F-07 |
| FR20 | AI destekli doğal dil sorgusu, kurum onayı şart | E12 | A | Could | F-08 |
| FR21 | Gerçek kurumsal entegrasyon, çok kullanıcı ve SSO | E14 | A | Won't | GATE-PROD |

## Fonksiyonel olmayan gereksinimler
| ID | Gereksinim | Statü | Önerilen kabul |
|---|---|---|---|
| NFR01 | Kullanılabilirlik/erişilebilirlik | V | Türkçe, klavye navigasyonu, etiketli form, durum sadece renkle anlatılmaz |
| NFR02 | Güvenlik ve sentetik veri | G | Runtime sadece loopback; dış servis, gerçek kayıt, keyfi dosya yükleme yok; yalnız izinli sentetik Excel/CSV aktarımı |
| NFR03 | Erişim kontrolü | G/A | Tek kullanıcı yerel demo; gerçek RBAC/SSO pilot dışı, üretim kapısında zorunlu |
| NFR04 | Değişiklik izlenebilirliği | V | Gelişme ve değişiklik kaydı, demo kullanıcı etiketi; değiştirilemez güvenlik logu iddiası yok |
| NFR05 | Veri bütünlüğü | V | FK, unique, enum, transaction, anlamlı 4xx, 0 ile bilinmiyor ayrımı |
| NFR06 | Bakım yapılabilirlik | V | README, migration, test, kilit dosyaları, karar günlüğü |
| NFR07 | Ölçeklenebilirlik | V | Modüler monolit, PostgreSQL geçişi için tasarım; performans garantisi yok |
| NFR08 | Birlikte çalışabilirlik | A | Sürümlemeli API; gerçek kaynak/izin/entegrasyon keşfi yapılmadan bağlanma yok |
| NFR09 | Performans | V | 1000 sentetik işte yerel liste API p95 < 500 ms hedefi; ölçüm ortamı kaydedilir, garanti değildir |
| NFR10 | Veri güncelliği | V | Son anlamlı güncelleme + eşik, eksik güncelleme görünür; gerçek zaman iddiası yok |
| NFR11 | Hata ve kurtarma | V | İş değişikliği atomik; başarısız kayıt görünür; demo DB sıfırlama sadece açık kullanıcı onayıyla |
| NFR12 | Yerelleştirme | V | Türkçe metin, tr-TR tarih/arama, UTC saklama ve Europe/Istanbul gösterimi |

## İzlenebilirlik ve değişiklik
Yeni bir ihtiyaç eklenirse FR kimliği, kaynak E/validation ID, statü, öncelik, kabul kriteri ve kart birlikte güncellenir. Bir gereksinim ancak mentörün açık geri bildirimi VALIDATION_LOG'a yazılırsa 'onaylandı' olur. Teknik geliştirmeye izin verilmesi gereksinim onayı sayılmaz. Uygulama ayrıntısı belirsizse kullanıcının onayına sunulacak bir varsayım olarak işaretlenir.

## v0.2 ek gereksinimler
| ID | Sistem davranışı / kabul özeti | İz | Statü | Öncelik | Kart |
|---|---|---|---|---|---|
| BR06 | Trello’ya ihtiyaç olmadan görev yönetmek | E18 | D | — | S5-01/02 |
| BR07 | Power BI’a ihtiyaç olmadan kaynak veriyi görselleştirmek | E19 | D | — | S7-02/03 |
| FR22 | Tek görev kaydı üzerinden liste ve Kanban; durum, sorumlu, tarih, öncelik, filtre; klavye ile durum değişimi | E18,BR06 | D (işlev), V (görünüm) | Must | S5-02 |
| FR23 | Analitik filtreleri, hedef/gerçekleşme, trend, tabloya iniş, kaynak dönemi, son başarılı aktarım ve eksik veri | E19,BR07 | V | Must | S7-03 |
| FR24 | Aktarım önizleme, alan eşleme, hatalı satır raporu, batch kimliği ve idempotent tekrar; hesaplı göstergede kaynak izi | E19,BR07 | V | Must | S7-02 |
| FR25 | Eylem odaklı kokpit: dikkat gerektiren işler, portföy, seçili işin geçmiş/şimdi/sonraki adımı ve etkileri | E00,E20 | V | Must | S7-01 |
| FR26 | Onaylı yerel Excel kaynağından zamanlanmış/otomatik yenileme; gerçek entegrasyon yalnız geçiş kapısından sonra | E19 | A (mekanizma) | Should | F-09 |
| FR27 | İzole what-if senaryosu; operasyonel veriyi değiştirmez; başlangıçta yalnız doğrulanmış ilişki üzerinden potansiyel etki | E20,BR04 | V | Could | F-10 |

NFR13 (V): KPI'ların birim, dönem, yön, formül ve veri kapsaması görünür; bilinmeyen ≠ 0; yüzde değerlerini toplama veya ortalama alma kuralı tanımlanmadan agregasyon yok. NFR14 (G): sentetik giriş, güvenli parse, dosya boyutu/satır sınırı, formül/makro/dış bağlantı çalıştırmama. NFR15 (V): görev durumu değişikliği tek transaction; liste, pano, kokpit aynı kayıtları okur. NFR16 (V): yönetici odağındaki uyarılar açıklanabilir, tekrarsız ve filtrelenebilir; gizli skorlama yok.
