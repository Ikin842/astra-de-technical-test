# Data Engineer Assessment 

![Python](https://img.shields.io/badge/Python-3.10-blue)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15.0-blue)
![Kafka](https://img.shields.io/badge/Kafka-latest-red)


## 📝 Assignment Overview

### **Module 1: Data Modeling & Query Design**

1. **Running table customer, sales dan after sales**  
   - File: `source/controller/ingest.py`  
Keterangan:
Script ini digunakan untuk melakukan proses ingest data awal ke dalam database, meliputi tabel customers, sales, dan after_sales. Data akan dibaca dari file sumber (CSV) kemudian dimasukkan ke dalam layer bronze sebagai raw data sebelum dilakukan proses transformasi lebih lanjut.
     ```bash
     python main.py ingest run
     ```

2. **Streamlit Pages**  
   - File: `source/pages/streamlit_pages.py`  
Keterangan:
Script ini digunakan sebagai antarmuka (UI) sederhana untuk melakukan input data secara manual. Data yang diinput melalui Streamlit akan diproses dan dikirim ke Kafka sebagai message, yang kemudian akan dikonsumsi oleh consumer untuk dimasukkan ke dalam layer bronze.
     ```bash
     streamlit run main.py
     ```

3. **Kafka Consumer**  
   - File: `source/controller/consumer.py`  
Keterangan:
Script ini berfungsi sebagai consumer Kafka. Consumer ini membaca data yang dikirim ke Kafka topic oleh Streamlit atau producer lain, lalu memproses dan memasukkan data tersebut ke dalam layer bronze sebagai raw data. Dengan cara ini, data stream dapat di-handle secara real-time.
     ```bash
     python main.py consumer run
     ```

3. **Airflow DAG**  
   - File: `source/sales_dags.py`  
Keterangan:
Script ini berisi DAG Airflow yang mengatur pipeline ETL dari layer bronze ke silver dan gold. DAG ini mengeksekusi task transformasi data, pembersihan, dan refresh materialized view secara terjadwal atau manual, sehingga memastikan data mart selalu up-to-date.

4. **Transform Data Without Airflow**  
   - File: `source/bronze_to_silver_local.py`  
     ```bash
     python main.py bronze_silver run
     ```








### **Flow Pipeline**


![alt text](image.png)