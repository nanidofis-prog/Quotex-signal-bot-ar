import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="بوت إشارات Quotex", layout="wide")

st.title("📊 بوت إشارات Quotex")
st.subheader("استراتيجية: فخ السيولة + شموع انعكاسية")
st.markdown("⏱ مدة الصفقة: 5 دقائق | 🕒 التحديث تلقائي كل دقيقة")

# بيانات وهمية كنموذج
data = [
    {"الزوج": "EUR/USD", "الاتجاه": "⬇️ بيع", "نوع الشمعة": "ابتلاع بيعي", "قوة الإشارة": "🔥 قوي", "تنبيه": "🔔"},
    {"الزوج": "GBP/JPY", "الاتجاه": "⬆️ شراء", "نوع الشمعة": "مطرقة", "قوة الإشارة": "✅ متوسط", "تنبيه": "🔕"},
    {"الزوج": "USD/CHF", "الاتجاه": "⬇️ بيع", "نوع الشمعة": "دوجي", "قوة الإشارة": "⚠️ ضعيف", "تنبيه": "🔕"},
]

df = pd.DataFrame(data)

# عرض التاريخ والوقت الحالي
st.markdown(f"🕒 آخر تحديث: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# عرض الجدول
st.dataframe(df, use_container_width=True)

st.markdown("---")
st.info("📱 يعمل بشكل مثالي على الهاتف المحمول.\n🔔 سيتم إضافة خاصية التنبيه الصوتي لاحقًا.")
