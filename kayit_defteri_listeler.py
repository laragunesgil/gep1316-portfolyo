# Sosyoloji dijital arşiv kaynak incelemelerini listelerle kaydeder ve özetler.
# Kayıtlar program çalıştığı sürece bellekte tutulur.

# Tarihleri standart kütüphane ile doğrulamak için datetime sınıfını içe aktarır.
from datetime import datetime  # Tarih biçimini ve geçerli takvim günlerini kontrol eder.


# Verilen bilgilerle yeni bir kayıt oluşturup kayıt listesine ekler.
def kayit_ekle(kayitlar, kaynak_kodu, inceleme_tarihi, incelenen_sayfa_sayisi, ilgi_puani):  # Fonksiyonun parametrelerini tanımlar.
    for mevcut_kayit in kayitlar:  # Listedeki kayıtları olası tekrarlar için inceler.
        if (  # Dört alanın da eşleşip eşleşmediğini kontrol eder.
            mevcut_kayit[0] == kaynak_kodu  # Kaynak kodlarını karşılaştırır.
            and mevcut_kayit[1] == inceleme_tarihi  # Tarihleri karşılaştırır.
            and mevcut_kayit[2] == incelenen_sayfa_sayisi  # Sayfa sayılarını karşılaştırır.
            and mevcut_kayit[3] == ilgi_puani  # İlgi puanlarını karşılaştırır.
        ):  # Dört alan da aynıysa tekrar kayıt bulunmuştur.
            return None  # Kaydı eklemeden tekrar olduğunu bildirir.
    yeni_kayit = [kaynak_kodu, inceleme_tarihi, incelenen_sayfa_sayisi, ilgi_puani]  # Dört alanı belirli sırayla içeren listeyi oluşturur.
    kayitlar.append(yeni_kayit)  # Yeni kaydı ana listenin sonuna ekler.
    return yeni_kayit  # Eklenen listeyi fonksiyonun sonucu olarak döndürür.


# Bütün kayıtları tablo biçiminde ekrana yazdırır.
def kayitlari_listele(kayitlar):  # Kayıt listesini parametre olarak alır.
    if not kayitlar:  # Listenin boş olup olmadığını kontrol eder.
        print("Kayıt bulunamadı.")  # Boş liste için bilgi verir.
        return  # Fonksiyonu bitirir ve None döndürür.
    print(f"{'Kaynak kodu':<14} {'İnceleme tarihi':<17} {'Sayfa sayısı':<14} {'İlgi puanı':<10}")  # Tablo başlıklarını yazar.
    print("-" * 58)  # Başlıklarla kayıtları ayıran çizgiyi yazar.
    for kayit in kayitlar:  # Listedeki her kaydı sırayla alır.
        print(f"{kayit[0]:<14} {kayit[1]:<17} {kayit[2]:<14} {kayit[3]:<10}")  # Sıra numaralarına göre kaydın alanlarını gösterir.


# Başlangıç tarihinden sonraki kayıtları yeni bir listede döndürür.
def tarihten_sonraki_kayitlar(kayitlar, baslangic_tarihi):  # Kayıt listesini ve başlangıç tarihini parametre alır.
    return [kayit for kayit in kayitlar if kayit[1] > baslangic_tarihi]  # İkinci sıradaki tarih alanı ileri olan kayıtları seçer.


# Kayıt sayısını, sayfa toplamını ve ortalamasını bulup bir liste döndürür.
def ozet_hesapla(kayitlar):  # Kayıt listesini parametre olarak alır.
    kayit_sayisi = len(kayitlar)  # Listedeki kayıt sayısını bulur.
    toplam_incelenen_sayfa_sayisi = sum(kayit[2] for kayit in kayitlar)  # Üçüncü sıradaki sayfa sayılarını toplar.
    if kayit_sayisi == 0:  # Listenin boş olup olmadığını kontrol eder.
        return [0, 0, 0, None]  # Boş liste için sıfır değerleri ve en yüksek kayıt olmadığını döndürür.
    ortalama_incelenen_sayfa_sayisi = toplam_incelenen_sayfa_sayisi / kayit_sayisi  # Sayfa ortalamasını hesaplar.
    en_cok_sayfa_incelenen_kayit = kayitlar[0]  # İlk kaydı şimdilik en yüksek kayıt kabul eder.
    for kayit in kayitlar:  # Listedeki kayıtları sırayla inceler.
        if kayit[2] > en_cok_sayfa_incelenen_kayit[2]:  # Üçüncü sıradaki sayfa sayısını karşılaştırır.
            en_cok_sayfa_incelenen_kayit = kayit  # Daha yüksek sayfalı kaydı seçer.
    return [kayit_sayisi, toplam_incelenen_sayfa_sayisi, ortalama_incelenen_sayfa_sayisi, en_cok_sayfa_incelenen_kayit]  # Özeti sıralı bir liste olarak döndürür.


# Tarihin YYYY-AA-GG biçiminde ve takvimde geçerli olup olmadığını denetler.
def tarih_gecerli_mi(tarih):  # Kontrol edilecek metin tarihini parametre olarak alır.
    try:  # Tarihi gün, ay ve yıl olarak okumayı dener.
        donusturulmus_tarih = datetime.strptime(tarih, "%Y-%m-%d")  # Tarihi beklenen biçimde dönüştürür.
        return donusturulmus_tarih.strftime("%Y-%m-%d") == tarih  # Biçimin tam olarak YYYY-AA-GG olduğunu doğrular.
    except ValueError:  # Tarih biçimi hatalıysa veya gün takvimde yoksa bu bölüme geçer.
        return False  # Tarihin geçersiz olduğunu bildirir.


# Kayıt ekleme, listeleme, filtreleme ve özet işlemlerini menüden yönetir.
def menu():  # Kullanıcı menüsünü başlatır.
    kayitlar = []  # Program açıldığında boş bir kayıt listesi oluşturur.
    while True:  # Kullanıcı çıkışı seçene kadar menüyü tekrarlar.
        print("\n--- Sosyoloji Dijital Arşiv Kayıt Defteri (Listeler) ---")  # Menü başlığını gösterir.
        print("1 - Yeni kayıt ekle")  # Kayıt ekleme seçeneğini gösterir.
        print("2 - Bütün kayıtları listele")  # Listeleme seçeneğini gösterir.
        print("3 - Bir tarihten sonraki kayıtları filtrele")  # Filtreleme seçeneğini gösterir.
        print("4 - Özeti göster")  # Özet seçeneğini gösterir.
        print("0 - Çıkış")  # Çıkış seçeneğini gösterir.
        secim = input("Seçiminiz: ").strip()  # Kullanıcının menü seçimini metin olarak alır.
        if secim == "1":  # Kullanıcı kayıt ekleme seçeneğini seçtiyse çalışır.
            while True:  # Boş kaynak kodu girilirse yeniden sorar.
                kaynak_kodu = input("Kaynak kodu: ").strip()  # Kaynak kodunu alıp baştaki ve sondaki boşlukları siler.
                if kaynak_kodu:  # Kaynak kodunun boş olmadığını kontrol eder.
                    break  # Geçerli kaynak koduyla döngüden çıkar.
                print("Kaynak kodu boş bırakılamaz.")  # Boş kod için uyarı verir.
            while True:  # Geçerli tarih girilene kadar tarihi yeniden sorar.
                inceleme_tarihi = input("İnceleme tarihi (YYYY-AA-GG): ").strip()  # İnceleme tarihini alır.
                if tarih_gecerli_mi(inceleme_tarihi):  # Tarihin biçimini ve takvim gününü kontrol eder.
                    break  # Geçerli tarihle döngüden çıkar.
                print("Geçersiz tarih; örneğin 2026-11-29 biçiminde geçerli bir tarih girin.")  # Hatalı tarih için uyarı verir.
            while True:  # Pozitif tam sayı girilene kadar sayfa sayısını yeniden sorar.
                try:  # Sayfa girişini tam sayıya çevirmeyi dener.
                    incelenen_sayfa_sayisi = int(input("İncelenen sayfa sayısı: ").strip())  # Sayfa sayısını tam sayı olarak alır.
                    if incelenen_sayfa_sayisi > 0:  # Sayfa sayısının sıfırdan büyük olup olmadığını denetler.
                        break  # Geçerli sayıyla döngüden çıkar.
                    print("Sayfa sayısı en az 1 olmalıdır.")  # Sıfır veya negatif değer için uyarı verir.
                except ValueError:  # Giriş tam sayıya çevrilemiyorsa bu bölüme geçer.
                    print("Sayfa sayısı için tam sayı girin.")  # Sayı olmayan giriş için uyarı verir.
            while True:  # 1 ile 5 arasında puan girilene kadar puanı yeniden sorar.
                try:  # İlgi puanı girişini tam sayıya çevirmeyi dener.
                    ilgi_puani = int(input("İlgi puanı (1-5): ").strip())  # İlgi puanını tam sayı olarak alır.
                    if 1 <= ilgi_puani <= 5:  # Puanın izin verilen aralıkta olup olmadığını denetler.
                        break  # Geçerli puanla döngüden çıkar.
                    print("İlgi puanı 1 ile 5 arasında olmalıdır.")  # Aralık dışındaki puan için uyarı verir.
                except ValueError:  # Giriş tam sayıya çevrilemiyorsa bu bölüme geçer.
                    print("İlgi puanı için tam sayı girin.")  # Sayı olmayan puan için uyarı verir.
            eklenen_kayit = kayit_ekle(kayitlar, kaynak_kodu, inceleme_tarihi, incelenen_sayfa_sayisi, ilgi_puani)  # Geçerli bilgileri ekleme fonksiyonuna gönderir.
            if eklenen_kayit is None:  # Fonksiyon tekrar kayıt bulduysa bu bölüme geçer.
                print("Bu kayıt zaten listede; tekrar eklenmedi.")  # Tekrar kaydın eklenmediğini bildirir.
            else:  # Yeni kayıt başarıyla eklendiyse bu bölüme geçer.
                print("Kayıt eklendi.")  # Ekleme işleminin tamamlandığını bildirir.
        elif secim == "2":  # Kullanıcı bütün kayıtları listeleme seçeneğini seçtiyse çalışır.
            kayitlari_listele(kayitlar)  # Kayıt listesini tablo biçiminde gösterir.
        elif secim == "3":  # Kullanıcı tarihe göre filtreleme seçeneğini seçtiyse çalışır.
            while True:  # Geçerli bir başlangıç tarihi girilene kadar tarihi yeniden sorar.
                baslangic_tarihi = input("Başlangıç tarihi (YYYY-AA-GG): ").strip()  # Filtreleme tarihini alır.
                if tarih_gecerli_mi(baslangic_tarihi):  # Başlangıç tarihinin biçimini ve takvim gününü denetler.
                    break  # Geçerli tarihle döngüden çıkar.
                print("Geçersiz tarih; örneğin 2026-11-29 biçiminde geçerli bir tarih girin.")  # Hatalı filtre tarihi için uyarı verir.
            filtrelenmis_kayitlar = tarihten_sonraki_kayitlar(kayitlar, baslangic_tarihi)  # Başlangıç tarihinden sonraki kayıtları bulur.
            kayitlari_listele(filtrelenmis_kayitlar)  # Filtrelenmiş kayıtları tablo biçiminde gösterir.
        elif secim == "4":  # Kullanıcı özet seçeneğini seçtiyse çalışır.
            ozet = ozet_hesapla(kayitlar)  # Kayıtların özet bilgilerini hesaplar.
            print(f"Kayıt sayısı: {ozet[0]}")  # Kayıt sayısını gösterir.
            print(f"Toplam incelenen sayfa: {ozet[1]}")  # İncelenen sayfaların toplamını gösterir.
            print(f"Ortalama incelenen sayfa: {ozet[2]:.2f}")  # Sayfa ortalamasını iki ondalıkla gösterir.
            en_yuksek_kayit = ozet[3]  # Dördüncü sıradaki en çok sayfası incelenen kaydı alır.
            if en_yuksek_kayit is None:  # Kayıt yoksa en yüksek kaydın bulunmadığını kontrol eder.
                print("En çok sayfa incelenen kayıt: yok.")  # Boş liste için bilgi verir.
            else:  # En az bir kayıt varsa bu bölüme geçer.
                print(f"En çok sayfa incelenen kayıt: {en_yuksek_kayit[0]} ({en_yuksek_kayit[2]} sayfa)")  # En yüksek kayıt kodunu ve sayfa sayısını gösterir.
        elif secim == "0":  # Kullanıcı çıkış seçeneğini seçtiyse çalışır.
            print("Program kapatıldı.")  # Programın kapanacağını bildirir.
            break  # Menü döngüsünü bitirir.
        else:  # Menüde bulunmayan başka bir değer girildiyse çalışır.
            print("Geçersiz seçim; lütfen menüdeki seçeneklerden birini girin.")  # Hatalı seçim için uyarı verir.


# Dosya doğrudan çalıştırıldığında menüyü başlatır.
if __name__ == "__main__":  # Dosyanın doğrudan çalıştırılıp çalıştırılmadığını kontrol eder.
    menu()  # Kullanıcı menüsünü başlatır.
