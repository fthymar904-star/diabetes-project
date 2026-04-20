
import streamlit as st
import pandas as pd
import pickle

# تحميل الموديل والـ encoder
with open('Diabetes_Model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('Label_encoder.pkl', 'rb') as f:
    encoders = pickle.load(f)

st.title("🏥 نظام تقييم مخاطر السكري")
st.write("أدخل البيانات للحصول على التقييم الفوري")

# خانات الإدخال
age = st.number_input("السن", 1, 100)
bmi = st.number_input("مؤشر كتلة الجسم BMI")
glucose = st.number_input("مستوى الجلوكوز")

if st.button("تحليل"):
    st.success("جاري التحليل...")
