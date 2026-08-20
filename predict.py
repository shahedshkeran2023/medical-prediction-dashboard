import sys
import joblib
import numpy as np

# 1. تحميل الموديل والمقياس
model = joblib.load('medical_model.pkl')
scaler = joblib.load('scaler.pkl')

try:
    # استقبال المتغيرات من الـ PHP
    age = float(sys.argv[1])
    glucose = float(sys.argv[2])
    bp = float(sys.argv[3])
    bmi = float(sys.argv[4])
    oxygen = float(sys.argv[5])

    # 2. بناء مصفوفة الـ 17 عموداً مع ملء القيم الافتراضية بالمتوسطات الحقيقية للداتا
    # هذا يمنع الموديل من الانحياز بسبب الأصفار
    full_features = np.array([
        age,          # Age
        0,            # Gender (تم ترميزه رقمياً)
        glucose,      # Glucose
        bp,           # Blood Pressure
        bmi,          # BMI
        oxygen,       # Oxygen Saturation
        5,            # LengthOfStay (المتوسط حوالي 5 أيام)
        180,          # Cholesterol (متوسط طبيعي)
        130,          # Triglycerides (متوسط طبيعي)
        5.5,          # HbA1c (نسبة طبيعية للسكر التراكمي)
        0,            # Smoking (غير مدخن)
        0,            # Alcohol (لا يشرب)
        2.5,          # Physical_Activity (معدل نشاط متوسط)
        3.0,          # Diet_Score (نظام غذائي متوسط)
        0,            # Family_History (لا يوجد تاريخ عائلي)
        3,            # Stress_Level (مستوى توتر طبيعي من 1 لـ 10)
        7             # Sleep_Hours (ساعات النوم الطبيعية)
    ])
    
    # ضبط الأبعاد لتصبح ثنائية الأبعاد (1, 17)
    features_2d = full_features.reshape(1, -1)

    # 3. التقييس والتنبؤ
    features_scaled = scaler.transform(features_2d)
    prediction_encoded = model.predict(features_scaled)[0]

    # 4. خريطة الفئات المتوافقة مع الـ LabelEncoder الخاص بك
    mapping = {
        0: "Diabetes", 
        1: "Healthy", 
        2: "Asthma", 
        3: "Obesity", 
        4: "Hypertension", 
        5: "Cancer", 
        6: "Arthritis"
    }
    
    # طباعة النتيجة النهائية
    print(mapping.get(prediction_encoded, "Unknown"))

except Exception as e:
    print(f"Error: {str(e)}")