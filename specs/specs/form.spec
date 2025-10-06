# Form sayfası testi

##TC001 Kayıt formu görüntüleme
* <url> siteyi aç
* Enter firstName "name"
* Enter lastName "surname"

##TC002 Ad ve soyad alanlarına geçerli karakterlerle giriş yap
* First Name'e <name> değerini gir
* Last Name'e <surname> değerini gir
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC003 Ad ve soyad alanlarına geçersiz karakterlerle giriş yap
* First Name'e <invalidName> değerini gir   
* Last Name'e <invalidSurname> değerini gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC004 Zorunlu alanları boş bırak
* First Name ve Last Name alanlarını boş bırak
* Submit butonuna tıkla
* Zorunlu alan uyarı mesajını doğrula

##TC005 Formu temizle
* First Name ve Last Name alanlarına geçerli değerler gir      
* Clear butonuna tıkla
* Alanların boş olduğunu doğrula

##TC006 Büyük/küçük harf duyarlılığı
* First Name ve Last Name alanlarına büyük harflerle değerler gir
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC007 Uzun isim girişi
* First Name ve Last Name alanlarına 50 karakterden uzun isimler gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC008 Özel karakter girişi
* First Name ve Last Name alanlarına özel karakterler içeren isimler gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC009 Sayfa yeniden yükleme testi
* Formu doldur
* Sayfayı yeniden yükle
* Formun boş olduğunu doğrula

##TC010 Tarayıcı geri butonu testi
* Formu doldur ve gönder
* Tarayıcının geri butonuna tıkla
* Formun boş olduğunu doğrula

##TC011 Kullanıcı cinsiyet seçeneklerinden birini seçer
* Cinsiyet seçeneklerinden birini seç
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC012 Geçersiz formatta e-posta girişi
* E-posta alanına geçersiz formatta bir e-posta gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC013 Seçim yapıldığında doğru radio button'ın aktşf olduğunu doğrula
* Radio button'lardan birini seç
* Seçilen radio button'ın aktif olduğunu doğrula

##TC014 Yanlış veri girişleri engellenmeli ve uyarı vermeli
* Geçersiz karakterler içeren isimler gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC015 Form alanlarının maksimum karakter sınırını aşan girişler
* First Name ve Last Name alanlarına maksimum karakter sınırını aşan isimler gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC016 Form alanlarının minimum karakter sınırını karşılamayan girişler
* First Name ve Last Name alanlarına minimum karakter sınırını karşılamayan isimler gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC017 Kullanıcı geçerli tarih formatında doğum tarihi girer
* Doğum tarihi alanına geçerli formatta bir tarih gir
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC018 Kullanıcı geçersiz tarih formatında doğum tarihi girer
* Doğum tarihi alanına geçersiz formatta bir tarih gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC019 Kullanıcı tüm zorunlu alanları doldurur
* Tüm zorunlu alanları geçerli verilerle doldur
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC020 Kullanıcı bazı zorunlu alanları boş bırakır
* Bazı zorunlu alanları boş bırak
* Submit butonuna tıkla
* Zorunlu alan uyarı mesajını doğrula

##TC021 Kullanıcı geçerli bir adres bilgisi girer
* Adres alanına geçerli bir adres gir
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC022 Kullanıcı listeden city seçimi yapar
* City dropdown menüsünden bir şehir seç
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC023 City seçilmeden gönderim yapılmaya çalışıldığında sistem uyarı verir.
* City dropdown menüsünden bir şehir seçme
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC024 Kullanıcı listeden state seçimi yapar
* State dropdown menüsünden bir eyalet seç
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC025 Hiçbir alan doldurulmadan form gönderilmeye çalışılır.
* Formu boş bırak
* Submit butonuna tıkla
* Zorunlu alan uyarı mesajını doğrula

##TC026 Kullanıcı geçerli bir telefon numarası girer
* Telefon numarası alanına geçerli bir numara gir
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC027 Kullanıcı geçersiz bir telefon numarası girer
* Telefon numarası alanına geçersiz bir numara gir
* Submit butonuna tıkla
* Hata mesajını doğrula

##TC028 Form gönderilemez, zorunlu alanlar sistem tarafından işaretlenir.
* Zorunlu alan uyarılarının göründüğünü doğrula

##TC029 Form 3 kez art arda geçerli verilerle doldurulup gönderilir.
* Formu "3" kez doldur ve gönder
* Her gönderim sonrası modal penceresinin açıldığını doğrula

##TC030 Form 3 kez art arda geçersiz verilerle doldurulup gönderilir.
* Formu "3" kez geçersiz verilerle doldur ve gönder
* Her gönderim sonrası hata mesajının göründüğünü doğrula

##TC031 Kullanıcı formu doldururken tarayıcıyı kapatır ve tekrar açar
* Formu doldur
* Tarayıcıyı kapat ve tekrar aç
* Formun boş olduğunu doğrula

##TC032 Kullanıcı formu doldururken sayfayı yeniler
* Formu doldur
* Sayfayı yenile
* Formun boş olduğunu doğrula

##TC033 Kullanıcı bir veya birden fazla hobi seçer.
* Hobbies alanında "Music" seç
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC034 Kullanıcı tüm hobileri seçer.
* Hobbies alanında tüm seçenekleri seç
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula

##TC035 Kullanıcı hobi seçmeden formu gönderir.
* Hobbies alanında hiçbir seçenek seçme
* Submit butonuna tıkla
* Kayıt başarılı mesajını doğrula









