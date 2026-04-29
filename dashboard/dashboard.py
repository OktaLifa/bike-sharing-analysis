import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import os

# Set style seaborn
sns.set(style='dark')

# Mendapatkan path absolut dari folder tempat dashboard.py berada
current_dir = os.path.dirname(os.path.abspath(__file__))
# Menggabungkan path folder dengan nama file data
file_path = os.path.join(current_dir, "main_data.csv")

# Load data menggunakan path yang sudah dinamis
all_df = pd.read_csv(file_path)

# --- HELPER FUNCTIONS ---
def create_daily_rent_df(df):
    # Menggunakan 'date' dan 'total_rentals_day' sesuai file main_data.csv
    daily_rent_df = df.resample(rule='D', on='date').agg({
        "total_rentals_day": "max" # Menggunakan max karena nilai harian sama di setiap baris jam pada tanggal yang sama
    }).reset_index()
    daily_rent_df.rename(columns={"total_rentals_day": "rental_count"}, inplace=True)
    return daily_rent_df

def create_hourly_rent_df(df):
    # Menggunakan 'hour' dan 'total_rentals_hour'
    hourly_rent_df = df.groupby("hour").agg({
        "total_rentals_hour": "mean"
    }).reset_index()
    return hourly_rent_df

def create_weather_rent_df(df):
    # Menggunakan 'weather_condition_hour'
    weather_rent_df = df.groupby("weather_condition_hour").agg({
        "total_rentals_hour": "mean"
    }).reset_index()
    return weather_rent_df

# --- LOAD DATA ---
# Pastikan file main_data.csv ada di folder yang sama
all_df = pd.read_csv("main_data.csv")

# Konversi kolom 'date' menjadi datetime
all_df["date"] = pd.to_datetime(all_df["date"])

# --- SIDEBAR ---
min_date = all_df["date"].min()
max_date = all_df["date"].max()

with st.sidebar:
    st.image("https://ibb.co.com/Y42d2654")
    
    # Filter rentang waktu
    start_date, end_date = st.date_input(
        label='Rentang Waktu',
        min_value=min_date,
        max_value=max_date,
        value=[min_date, max_date]
    )

# Filter dataframe utama berdasarkan input user
main_df = all_df[(all_df["date"] >= str(start_date)) & 
                 (all_df["date"] <= str(end_date))]

# Menyiapkan dataframe untuk visualisasi
daily_rent_df = create_daily_rent_df(main_df)
hourly_rent_df = create_hourly_rent_df(main_df)
weather_rent_df = create_weather_rent_df(main_df)

# --- MAIN PAGE ---
st.header('Bike Sharing Dashboard 🚲')

# Metric total penyewaan
col1, col2 = st.columns(2)
with col1:
    total_rentals = daily_rent_df.rental_count.sum()
    st.metric("Total Penyewaan", value=f"{int(total_rentals):,}")
with col2:
    avg_rentals = round(daily_rent_df.rental_count.mean(), 1)
    st.metric("Rata-rata Harian", value=avg_rentals)

# Visualisasi 1: Tren Harian
st.subheader('Daily Rentals Trend')
fig, ax = plt.subplots(figsize=(16, 8))
ax.plot(
    daily_rent_df["date"],
    daily_rent_df["rental_count"],
    marker='o', 
    linewidth=2,
    color="#90CAF9"
)
ax.set_ylabel("Total Rentals")
ax.set_xlabel("Date")
st.pyplot(fig)

# Visualisasi 2: Berdasarkan Jam dan Cuaca
st.subheader('Rental Patterns: By Hour and Weather')

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(20, 15))
    sns.barplot(
        x="hour", 
        y="total_rentals_hour", 
        data=hourly_rent_df, 
        palette=["#90CAF9" if x == hourly_rent_df.total_rentals_hour.max() else "#D3D3D3" for x in hourly_rent_df.total_rentals_hour],
        ax=ax
    )
    ax.set_title("Average Rentals by Hour", fontsize=30)
    ax.set_xlabel("Hour", fontsize=20)
    ax.set_ylabel(None)
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots(figsize=(20, 15))
    sns.barplot(
        x="weather_condition_hour", 
        y="total_rentals_hour", 
        data=weather_rent_df,
        palette="Blues_d",
        ax=ax
    )
    ax.set_title("Average Rentals by Weather Condition", fontsize=30)
    ax.set_xlabel("Weather Condition (1=Clear, 2=Mist, 3=Light Rain)", fontsize=20)
    ax.set_ylabel(None)
    st.pyplot(fig)

st.caption('Copyright (c) Okta Nuzulifa 2026')