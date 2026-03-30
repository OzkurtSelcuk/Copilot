import os

def get_aws_secret_key():
    # Sızıntı engellendi: Şifre artık kodun içinde değil, sistemden çekiliyor
    key = os.getenv("AWS_SECRET_KEY")
    if not key:
        return "UYARI: AWS_SECRET_KEY bulunamadı! (Güvenlik için environment variable kullanıldı)"
    return key

def connect():
    aws_secret_key = get_aws_secret_key()
    print(f"Bağlantı kuruluyor... Anahtar: {aws_secret_key}")

if __name__ == "__main__":
    connect()