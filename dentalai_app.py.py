import streamlit as st
import google.generativeai as genai
from PIL import Image
import numpy as np
import cv2

# --- إعدادات API ---
API_KEY = "AIzaSyCQtDXzbcDyyLfvjHC5iIpsNSvKIX_TifU" 
genai.configure(api_key=API_KEY)

st.set_page_config(page_title="Dental AI Pro 2.5", layout="wide")

# --- واجهة اختيار الموديل (حصرياً لعائلة 2.5) ---
st.sidebar.title("🚀 محركات الجيل الجديد")
model_choice = st.sidebar.selectbox(
    "اختر موديل 2.5 المفضل:",
    ["gemini-2.5-flash", "gemini-2.5-pro"],
    help="Flash للسرعة، و Pro للدقة الطبية القصوى."
)

model = genai.GenerativeModel(model_choice)

# --- بيانات المريض ---
st.sidebar.divider()
p_name = st.sidebar.text_input("اسم المريض")
p_age = st.sidebar.number_input("العمر", 1, 100, 25)
p_history = st.sidebar.text_area("التاريخ المرضي")

st.title("🦷 نظام Dental AI (إصدار 2.5 المتطور)")
st.info(f"المحرك النشط الآن: {model_choice}")

uploaded_file = st.file_uploader("ارفع صورة الأشعة...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("🖼️ معالجة الصورة")
        # فلتر لتحسين وضوح الأشعة للطبيب
        img_array = np.array(image.convert('RGB'))
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        enhanced = cv2.equalizeHist(gray)
        st.image(enhanced, caption="تحسين التباين التلقائي", use_container_width=True)
        
    with col2:
        st.subheader(f"🤖 تحليل {model_choice}")
        if st.button("إصدار التقرير الطبي"):
            with st.spinner("جاري التحليل العميق..."):
                try:
                    prompt = f"أنت استشاري طب أسنان. حلل هذه الأشعة بدقة لمريض اسمه {p_name}، عمره {p_age}. اكتب التقرير بالعربي."
                    response = model.generate_content([prompt, image])
                    st.success("✅ تم التحليل!")
                    st.markdown(response.text)
                except Exception as e:
                    if "429" in str(e):
                        st.error("⚠️ انتهت الحصة المجانية لهذا الموديل. انتظر دقيقة أو بدل بين Flash و Pro.")
                    else:
                        st.error(f"حدث خطأ: {e}")

    # الدردشة التفاعلية
    st.divider()
    st.subheader("💬 اسأل الذكاء الاصطناعي عن الحالة")
    query = st.text_input("مثلاً: هل يوجد تسوس في الطواحن؟")
    if query:
        try:
            chat_res = model.generate_content([f"بناءً على الأشعة وحالة المريض، {query}", image])
            st.info(f"💡 الرد: {chat_res.text}")
        except:
            st.warning("حاول مرة أخرى بعد قليل.")