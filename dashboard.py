import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Membaca data
data = pd.read_csv('all_data.csv')

# Judul Dashboard
st.title('Bike Rental')

# Header
st.header('Dashboard :sparkles:')

# Menampilkan Total Penyewaan Sepeda
col1, col2 = st.columns(2)
with col1:
    total_rentals = data['total_rentals'].sum()
    st.metric('Total Penyewaan Sepeda', total_rentals)
with col2:
# Menghitung total penyewaan berdasarkan apakah itu hari libur atau tidak
    holiday_comparison = data.groupby(by='holiday').agg({'total_rentals': 'sum'})
    plt.figure(figsize=(6, 3))
    plt.pie(holiday_comparison['total_rentals'], labels=['Tidak Libur', 'Libur'], autopct='%1.1f%%', colors=['#ff9999', '#66b3ff'])
    plt.title('Penyewaan Sepeda: Hari Libur vs Hari Biasa')
    st.pyplot(plt)


# Mengubah kolom 'record_date' menjadi format datetime
data['record_date'] = pd.to_datetime(data['record_date'])

# Membuat tren total penyewaan sepeda per bulan
monthly_rentals = data.groupby(data['record_date'].dt.to_period("M")).sum(numeric_only=True)['total_rentals']
monthly_rentals.index = monthly_rentals.index.to_timestamp()

# Menampilkan Line Chart untuk Tren Penyewaan Sepeda
st.write("Tren Total Penyewaan Sepeda Seiring Waktu")
st.line_chart(monthly_rentals)

plt.figure(figsize = (10,8))
data['weather_status'] = data['weather_status'].replace({
    1:'clear',
    2:'mist',
    3:'light_snow',
    4:'heavy rain'
})

sns.scatterplot(data =data, x = 'temp', y = 'total_rentals', hue = 'weather_status', palette = 'coolwarm')
plt.title('Penyewaan Sepeda Berdasarkan Suhu dan Cuaca')
plt.xlabel('Suhu (dalam skala normalisasi)')
plt.ylabel('Perentalan Sepeda')
st.pyplot(plt)
