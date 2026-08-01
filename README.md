# bootcamp-project
Yapay Zeka Teknoloji Akademisi Bootcamp proje reposu.

# SmartSched - Yapay Zekâ Tabanlı Akıllı Toplantı Asistanı

Yapay Zeka ve Teknoloji Akademisi Bootcamp proje reposu.

## Takım İsmi

Team - 314

## Takım Üyeleri ve Rolleri

| İsim                    | Rol           |
| ----------------------- | ------------- |
| Dilara Şenay            | Scrum Master  |
| Emre Subaşı             | Product Owner |
| Zeynep Buse Kutlu       | Developer     |
| Muhammed Mustafa GÖKTAŞ | Developer     |
| Ezgi Berra Demirel      | Developer     |

---

# Ürünle İlgili Bilgiler

## Ürün İsmi

SmartSched

## Ürün Açıklaması

SmartSched, ekiplerin ortak toplantı zamanı belirlerken yaşadığı zaman kaybını azaltmayı amaçlayan yapay zekâ destekli bir toplantı planlama asistanıdır.

Proje, klasik takvim çakıştırma yaklaşımının ötesine geçerek ekip üyelerinin yoğunluklarını, geçmiş toplantı alışkanlıklarını ve kişisel kısıtlarını dikkate almayı hedefler. Bu sayede ekip için en uygun toplantı zamanının belirlenmesi ve toplantı davet sürecinin daha verimli hale getirilmesi amaçlanmaktadır.

Sprint 1 kapsamında geliştirilen dosyalar ürünün tamamlanmış hali değildir. Bu sprintte proje fikrini doğrulamak ve teknik yaklaşımı test etmek amacıyla ilk prototip çalışmaları yapılmıştır.

## Ürün Özellikleri

* Ekip üyelerinin takvim yoğunluklarını analiz etme
* Ortak boş zaman aralıklarını belirleme
* Geçmiş toplantı verilerine göre toplantı başarı olasılığını tahmin etme
* Kullanıcı kısıtlarını lokal hafıza yapısında saklama
* Toplantı zamanı alternatiflerini puanlama
* Yapay zekâ destekli toplantı davet metni oluşturma
* Streamlit ile arayüz geliştirme hedefi

## Hedef Kitle

* Üniversite proje ekipleri
* Bootcamp ve hackathon takımları
* Uzaktan çalışan küçük ekipler
* Girişim ekipleri
* Scrum/Agile çalışan proje takımları

## Product Backlog URL

[Trello Board] (https://trello.com/b/izmUTa7k/google-bootcamp-2026-vb-ve-yz)

---

# Sprint 1

## Sprint Notları

Sprint 1 kapsamında SmartSched proje fikri netleştirilmiş, takım rolleri belirlenmiş ve projenin ilk teknik yaklaşımı oluşturulmuştur.

Bu sprintte amaç, ürünün final arayüzünü geliştirmek değil; toplantı planlama probleminin veri analizi, makine öğrenmesi ve hafıza yapısı ile çözülebilir olup olmadığını test etmektir.

Bu sprint sonunda ortaya çıkan dosyalar ürünün tamamlanmış hali değil, proje fikrini doğrulamak için hazırlanmış ilk prototip niteliğindedir.

## Backlog Düzeni ve Story Seçimleri

Sprint 1 backlog’u, ürünün temel fikrini doğrulamak ve teknik altyapı için ilk denemeleri yapmak üzere düzenlenmiştir.

Bu sprintte seçilen story’ler; proje fikrinin netleştirilmesi, veri setinin incelenmesi, ilk notebook prototipinin hazırlanması ve hafıza yapısının denenmesi üzerine kurulmuştur.

| Görev                          | Açıklama                                                                    | Durum        |
| ------------------------------ | --------------------------------------------------------------------------- | ------------ |
| Proje fikrinin netleştirilmesi | SmartSched’in problem, çözüm ve hedef kitlesi belirlendi.                   | Tamamlandı   |
| Takım rollerinin belirlenmesi  | Scrum Master, Product Owner ve Developer rolleri netleştirildi.             | Tamamlandı   |
| Veri setinin incelenmesi       | `Project Management (1).csv` dosyası ilk prototip için incelendi.           | Tamamlandı   |
| İlk prototip notebook’u        | `Prototype.ipynb` üzerinde ilk veri işleme ve modelleme denemeleri yapıldı. | Tamamlandı   |
| Hafıza yapısı denemesi         | `smartsched_memory.db` ile SQLite tabanlı lokal hafıza yapısı denendi.      | Tamamlandı   |
| Sprint dokümantasyonu          | Sprint 1 çıktılarının README’ye eklenmesi planlandı.                        | Tamamlandı |

## Daily Scrum

Daily Scrum süreci ekip üyelerinin uygunluk durumuna göre çevrim içi/asenkron şekilde yürütülmüştür.

Ekip içinde proje fikri, görev paylaşımı, veri seti, prototip geliştirme ve dokümantasyon süreci değerlendirilmiştir.

Daily Scrum sürecinde takip edilen ana başlıklar:

* Proje fikrinin netleştirilmesi
* Ekip rollerinin belirlenmesi
* Kullanılacak veri setinin değerlendirilmesi
* İlk prototip dosyasının hazırlanması
* Sprint 1 dokümantasyonunun oluşturulması

Daily Scrum ekran görüntüleri / toplantı notları:

![Daily Scrum](./Sprint1/tp2_sansurlu.png)
![Daily Scrum](./Sprint1/tp1_sansurlu.png)

## SprintBoard ScreenShotları

Sprint 1 görevleri Trello üzerinden takip edilmiştir.

Trello board üzerinde görevler “Yapılacaklar”, “Devam Edenler” ve “Tamamlananlar” şeklinde ayrılmıştır.

Trello Sprint Board ekran görüntüleri:

![Sprint 1 Trello Board](./Sprint1/trello.png)

![Sprint 1 Trello Board](./Sprint1/trello.png)

## Ürün Durumu: Ekran Görüntüleri

Sprint 1 sonunda ürünün kullanıcı arayüzü henüz geliştirilmemiştir. Bu nedenle bu sprintte ürün ekran görüntüsü yerine, projenin ilk teknik prototip durumu dokümante edilmiştir.

Sprint 1 sonunda repoda bulunan temel prototip dosyaları:

* `Project Management (1).csv`: İlk prototipte kullanılan veri dosyası
* `Prototype.ipynb`: Veri işleme, modelleme ve toplantı başarı tahmini denemelerinin yapıldığı notebook
* `smartsched_memory.db`: Kullanıcı kısıtlarını saklamak için denenen SQLite tabanlı lokal hafıza dosyası
* `README.md`: Proje ve Sprint 1 dokümantasyonu

Bu sprintte ürünün final ekranı değil, teknik uygulanabilirliği test edilmiştir. Arayüz ve kullanıcı deneyimi geliştirmeleri Sprint 2 kapsamında planlanmıştır.

## Sprint Review

Sprint 1 sonunda SmartSched fikrinin uygulanabilirliği ilk prototip üzerinden değerlendirilmiştir.

Proje; ekiplerin ortak toplantı zamanı belirleme sürecini kolaylaştıran, veri analizi ve yapay zekâ destekli bir toplantı asistanı olarak konumlandırılmıştır.

Sprint 1’de tamamlanan ana çıktılar:

* Proje fikri netleştirildi.
* Takım rolleri belirlendi.
* İlk veri seti repoya eklendi.
* İlk prototip notebook’u oluşturuldu.
* Makine öğrenmesi yaklaşımı denendi.
* SQLite tabanlı hafıza yapısı test edildi.
* Trello üzerinden görev takibi başlatıldı.

Sprint 2’de arayüz geliştirme, notebook kodlarının daha düzenli hale getirilmesi ve prototipin kullanıcıya gösterilebilir bir yapıya dönüştürülmesi hedeflenmektedir.

## Sprint Retrospective

Sprint 1 sürecinde proje fikri netleştirildi, takım rolleri belirlendi ve ilk prototip çalışmaları başlatıldı. Ürün arayüzü henüz geliştirilmediği için bu sprintte odak noktası veri setinin incelenmesi, notebook üzerinde ilk denemelerin yapılması ve proje yapısının belirlenmesi oldu.

Bir sonraki sprintte prototipin daha düzenli hale getirilmesi, arayüz geliştirmelerine başlanması, verilerin doğruluk payının arttırılması, Sistematik planlamada doğruluk oranının arttılıması hedefleniyor.

---
# Sprint 2

## Sprint Notları

Sprint 2 kapsamında SmartSched projesinin teknik prototipi kullanıcıya gösterilebilir bir arayüz yapısına taşınmaya başlanmıştır.

Bu sprintte amaç, Sprint 1’de notebook üzerinde doğrulanan veri işleme, toplantı tahmini ve hafıza yaklaşımını ürün arayüzüyle desteklemek; kullanıcıların toplantı planlama sürecini daha anlaşılır ve görsel bir şekilde takip edebilmesini sağlamaktır.

Bu sprint sonunda ortaya çıkan dosyalar ürünün tamamlanmış hali değildir. Bu sprintte frontend iskeleti oluşturulmuş, temel sayfalar hazırlanmış ve model karşılaştırma çalışmaları geliştirilmiştir.

## Backlog Düzeni ve Story Seçimleri

Sprint 2 backlog’u, Sprint 1’de oluşturulan teknik prototipin ürün arayüzüne taşınması ve modelleme tarafındaki çalışmaların geliştirilmesi üzerine düzenlenmiştir.

Bu sprintte seçilen story’ler; React tabanlı frontend yapısının oluşturulması, dashboard ekranının hazırlanması, takvim görünümünün eklenmesi, AI destekli toplantı önerisi sayfasının tasarlanması ve notebook tarafında model karşılaştırma çalışmalarının geliştirilmesi üzerine kurulmuştur.

| Görev | Açıklama | Durum |
| ---   |   ---    | ---   |
| Frontend proje iskeletinin oluşturulması | React ve Vite tabanlı frontend yapısı oluşturuldu. | Tamamlandı |
| Yönlendirme yapısının kurulması | Dashboard, Calendar, AI Planner, Login, Register ve User Profile sayfaları için route yapısı hazırlandı. | Tamamlandı |
| Dashboard ekranının hazırlanması | Toplantı özetleri, istatistik kartları ve öneri bileşenleri için temel dashboard yapısı oluşturuldu. | Tamamlandı |
| Takvim görünümünün oluşturulması | FullCalendar kullanılarak toplantıların takvim üzerinde gösterilmesi için ilk yapı hazırlandı. | Tamamlandı |
| Yeni toplantı ekleme modalı | Kullanıcının toplantı adı, tarih, saat ve süre bilgisi girebildiği modal yapı oluşturuldu. | Tamamlandı |
| AI Planner ekranı | Yapay zekâ destekli toplantı önerisi akışının gösterileceği sayfa tasarlandı. | Tamamlandı |
| Kullanıcı giriş/kayıt ekranları | Login ve Register sayfaları için temel arayüz yapısı oluşturuldu. | Tamamlandı |
| Model karşılaştırma çalışmaları | Random Forest modeline ek olarak XGBoost, CatBoost ve LightGBM karşılaştırma bölümü notebook’a eklendi. | Tamamlandı |
| Sprint 2 dokümantasyonu | Sprint 2 çıktılarının README’ye eklenmesi planlandı. | Tamamlandı |

## Daily Scrum

Daily Scrum süreci ekip üyelerinin uygunluk durumuna göre çevrim içi/asenkron şekilde yürütülmüştür.

Ekip içinde frontend geliştirme süreci, sayfa paylaşımı, model karşılaştırma çalışmaları, GitHub branch kullanımı ve Sprint 2 dokümantasyonu değerlendirilmiştir.

Daily Scrum sürecinde takip edilen ana başlıklar:

* Frontend klasör yapısının oluşturulması
* Dashboard, Calendar ve AI Planner sayfalarının geliştirilmesi
* Login/Register ekranlarının hazırlanması
* Notebook üzerinde model karşılaştırma çalışmalarının yapılması
* GitHub üzerinden branch ve pull request sürecinin takip edilmesi
* Sprint 2 dokümantasyonu ve ekran görüntülerinin hazırlanması

Daily Scrum ekran görüntüleri / toplantı notları:

![Daily Scrum](./Sprint2/sprint2.jpeg)
![Daily Scrum](#)

## SprintBoard ScreenShotları

Sprint 2 görevleri Trello üzerinden takip edilmiştir.

Trello board üzerinde görevler “Backlog”, “Devam Edenler” ve “Tamamlananlar” şeklinde ayrılmıştır.

Trello Sprint Board ekran görüntüleri:

![Sprint 2 Trello Board](./Sprint2/sprint2-trello.png)

## Ürün Durumu: Ekran Görüntüleri

Sprint 2 sonunda ürünün arayüz tarafı geliştirilmeye başlanmıştır. Bu sprintte React/Vite tabanlı frontend yapısı oluşturulmuş ve temel ekranlar hazırlanmıştır.

Sprint 2 sonunda repoda bulunan temel geliştirme çıktıları:

* `frontend/`: React/Vite tabanlı frontend proje klasörü
* `frontend/src/pages/Dashboard.jsx`: Dashboard ekranı
* `frontend/src/pages/Calendar.jsx`: Takvim ekranı
* `frontend/src/pages/AIPlanner.jsx`: AI destekli toplantı planlama ekranı
* `frontend/src/pages/Login.jsx`: Giriş ekranı
* `frontend/src/pages/Register.jsx`: Kayıt ekranı
* `frontend/src/pages/UserProfile.jsx`: Kullanıcı profil ekranı
* `frontend/src/components/AddMeetingModal.jsx`: Yeni toplantı ekleme modalı
* `frontend/src/components/CalendarView.jsx`: FullCalendar tabanlı takvim bileşeni
* `Prototype.ipynb`: Model karşılaştırma ve prototip çalışmaları

Ürün ekran görüntüleri:

![Login](./Sprint2/login.png)

![Register](./Sprint2/register.png)

![Settings](./Sprint2/settings1.png)

![Dashboard](./Sprint2/dashboard1.png)

![Calendar](./Sprint2/calendar1.png)

![Planner](./Sprint2/planner1.png)

## Sprint Review

Sprint 2 sonunda SmartSched projesinin notebook tabanlı teknik prototipten kullanıcıya gösterilebilir arayüz prototipine geçiş süreci değerlendirilmiştir.

Proje; ekiplerin toplantı planlama sürecini kolaylaştıran, takvim görünümü ve yapay zekâ destekli toplantı önerisi akışı bulunan bir asistan platformu olarak geliştirilmeye devam etmiştir.

Sprint 2’de tamamlanan ana çıktılar:

* React/Vite tabanlı frontend proje yapısı oluşturuldu.
* Dashboard ekranı hazırlandı.
* Takvim görünümü için FullCalendar entegrasyonu yapıldı.
* AI Planner sayfası oluşturuldu.
* Yeni toplantı ekleme modalı geliştirildi.
* Login, Register ve User Profile sayfaları hazırlandı.
* Mock veri yapısı ile arayüz bileşenleri test edildi.
* Notebook tarafında Random Forest, XGBoost, CatBoost ve LightGBM model karşılaştırmaları eklendi.

Sprint 3’te arayüz ile model çıktılarının daha entegre hale getirilmesi, kullanıcı akışının iyileştirilmesi ve projenin demo sunumuna hazırlanması hedeflenmektedir.

## Sprint Retrospective

Sprint 2 sürecinde ekip, teknik prototipin arayüz tarafına taşınmasına odaklanmıştır. Frontend geliştirme sürecinde sayfa yapıları ve temel bileşenler oluşturulmuş, notebook tarafında ise model karşılaştırma çalışmaları geliştirilmiştir.

Takım içi iletişim ve görev takibi asenkron olarak sürdürülmüş, GitHub branch kullanımı ve pull request süreci ile yapılan geliştirmelerin main branch’e aktarılması sağlanmıştır. Bu sprintte ürün tarafında daha görünür çıktılar elde edilmiş olsa da model çıktıları ile arayüz arasındaki bağlantının sonraki sprintte daha net hale getirilmesi gerektiği görülmüştür.

Bir sonraki sprintte arayüz akışının daha düzenli hale getirilmesi, AI toplantı önerisi ekranının model çıktılarıyla desteklenmesi, kullanıcı deneyiminin iyileştirilmesi, kolaylaştırılması ve final demo için ürünün daha bütünleşik bir yapıya getirilmesi hedeflenmektedir.

---

# Sprint 3


## Sprint Notları


## Backlog Düzeni ve Story Seçimleri


## Daily Scrum


## SprintBoard ScreenShotları


## Ürün Durumu: Ekran Görüntüleri


## Sprint Review
*
*
*
*
*


## Sprint Retrospective