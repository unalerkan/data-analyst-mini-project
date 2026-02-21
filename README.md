# Beginner Data Analyst Mini Project (Python + PostgreSQL)

Bu proje, **sifirdan baslayan** biri icin kucuk bir veri analizi akisini gosterir:
- PostgreSQL'de tablo olusturma
- Ornek veri yukleme
- Python ile SQL sorgulari calistirma
- CSV raporu ve basit grafik cikarma
- GitHub'a push

## 1. Proje Yapisi

```text
data-analyst-mini-project/
  sql/
    01_create_schema.sql
    02_seed_data.sql
  src/
    analyze_sales.py
  reports/
  requirements.txt
  .env.example
  .gitignore
  README.md
```

## 2. Gereksinimler

- Python 3.10+
- PostgreSQL 14+
- Git

## 3. PostgreSQL Hazirlik

Terminalde `psql` ile baglan:

```bash
psql -U postgres
```

Veritabaniyi olustur:

```sql
CREATE DATABASE analytics_demo;
```

Cik:

```sql
\q
```

## 4. SQL Dosyalarini Calistir

Proje klasorune gir:

```bash
cd data-analyst-mini-project
```

Tablolari olustur:

```bash
psql -U postgres -d analytics_demo -f sql/01_create_schema.sql
```

Ornek veriyi ekle:

```bash
psql -U postgres -d analytics_demo -f sql/02_seed_data.sql
```

## 5. Python Ortamini Kur

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 6. Ortam Degiskeni (.env)

Ornek dosyayi kopyala:

```bash
cp .env.example .env
```

`DB_USER` ve `DB_PASSWORD` degerlerini kendi PostgreSQL bilgilerine gore guncelle.

## 7. Analizi Calistir

```bash
python src/analyze_sales.py
```

Beklenen ciktilar:
- `reports/monthly_revenue.csv`
- `reports/top_customers.csv`
- `reports/monthly_revenue.png`

## 8. GitHub'a Push (Adim Adim)

### 8.1 Local git baslat

```bash
git init
git add .
git commit -m "Initial data analyst mini project"
```

### 8.2 GitHub'da repo olustur

GitHub'da yeni bos repo ac (ornek ad: `data-analyst-mini-project`).

### 8.3 Remote bagla ve push et

`<YOUR_GITHUB_URL>` kismini kendi repo URL'in ile degistir:

```bash
git branch -M main
git remote add origin <YOUR_GITHUB_URL>
git push -u origin main
```

## 9. Sonraki Gelistirme Fikirleri

- Tarih filtresi alan bir CLI parametresi ekle
- Daha fazla SQL analiz sorgusu yaz (sehir bazli gelir, musteri segmenti)
- Sonuclari bir dashboard aracina tasi (Metabase / Power BI)
