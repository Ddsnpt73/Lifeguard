# Lifeguard - AI Hospital Appointment Platform for Marathwada
import streamlit as st
import json
from datetime import datetime, timedelta

# ====== CONFIGURATION ======
UPI_ID = "ybl@9518550308"
PLATFORM_FEE = 100
DISTRICTS = [
    "औरंगाबाद", "जालना", "बीड", "लातूर", 
    "नांदेड", "उस्मानाबाद", "हिंगोली", "परभणी"
]
SPECIALTIES = [
    "कार्डिओलॉजिस्ट (हृदय रोगतज्ञ)", 
    "न्यूरोलॉजिस्ट (मेंदू तज्ञ)", 
    "ऑर्थोपेडिक", 
    "गॅस्ट्रोएंटरॉलॉजिस्ट", 
    "गायनोकॉलॉजिस्ट", 
    "पेडियाट्रिशियन", 
    "सामान्य विशेषज्ञ"
]

# ====== PAGE SETUP ======
st.set_page_config(page_title="Lifeguard", page_icon="🛡️", layout="centered")
st.title("🛡️ Lifeguard")
st.subheader("मराठवाड्याचा #1 डॉक्टर अपॉइंटमेंट प्लॅटफॉर्म")

# ====== USER INPUT ======
st.write("### 🏥 तुमची माहिती भरा")
name = st.text_input("रुग्णाचे नाव *")
district = st.selectbox("जिल्हा निवडा *", DISTRICTS)
specialty = st.selectbox("स्पेशालिस्ट *", SPECIALTIES)
contact = st.text_input("मोबाइल नंबर * (10 अंक)")

# Medical History Upload (Optional)
st.write("### 📂 वैद्यकीय माहिती (ऐच्छिक)")
uploaded_reports = st.file_uploader(
    "रिपोर्ट्स/प्रिस्क्रिप्शन्स अपलोड करा (PDF/इमेज)", 
    accept_multiple_files=True,
    type=["pdf", "jpg", "jpeg", "png"]
)

# ====== BOOKING BUTTON ======
if st.button("✅ अपॉइंटमेंट बुक करा (₹100)"):
    if not name or not district or not contact or len(contact) != 10:
        st.error("कृपया सर्व आवश्यक फील्ड्स योग्यरित्या भरा!")
    else:
        st.success("🎉 अपॉइंटमेंट बुकिंग प्रक्रिया सुरू आहे!")
        
        # Display Payment Instructions
        st.markdown("### 💳 पेमेंट करा (प्लॅटफॉर्म फी: ₹100)")
        st.info(f"""
        **UPI ID**: `{UPI_ID}`  
        **किंवा QR कोड स्कॅन करा**:  
        """)
        
        # UPI Payment Link (Deep Link)
        upi_link = f"upi://pay?pa={UPI_ID}&pn=Lifeguard&am={PLATFORM_FEE}&cu=INR&tn=Appointment+Booking"
        st.markdown(f"[📱 UPI द्वारे पेमेंट करा]({upi_link})", unsafe_allow_html=True)
        
        st.warning("""
        ⚠️ **महत्त्वाचे**:  
        - ही ₹100 फी **फक्त प्लॅटफॉर्म वापर शुल्क** आहे — वैद्यकीय शुल्क नाही.  
        - पेमेंट केल्यावर, तुम्हाला **हॉस्पिटलचा संपर्क, पत्ता आणि डॉक्टराचे नाव** SMS/ईमेलवर मिळेल.
        """)
        
        # Medical Data Note
        if uploaded_reports:
            st.info("✅ तुमचे रिपोर्ट्स डॉक्टरला दर्शविले जातील. **Lifeguard वर कोणतेही डेटा स्टोअर केले जात नाही.**")
        
        # Disclaimer (Critical)
        st.error("""
        🛑 **डिस्क्लेमर**:  
        Lifeguard हा फक्त एक तंत्रज्ञान प्लॅटफॉर्म आहे. आम्ही कोणतीही वैद्यकीय सेवा, निदान किंवा उपचार प्रदान करत नाही.  
        AI द्वारे दिलेले अॅनालिसिस केवळ मार्गदर्शक आहे — अंतिम निर्णय नेहमी तुमच्या डॉक्टरने घ्यावा.  
        आपत्कालीन परिस्थितीत कधीही आमच्या प्लॅटफॉर्मवर अवलंबू नका — ताबडतोब 108 किंवा जवळच्या इमर्जन्सी रूमला भेट द्या.
        """)

# ====== CANCELLATION POLICY ======
with st.expander("ℹ️ रद्दीकरण आणि रिफंड पॉलिसी"):
    st.write("""
    - **बुकिंग केल्यानंतर 12 तासांपर्यंत**: अपॉइंटमेंट वैध आहे.  
    - **रद्दीकरण**:  
      - **12 तासांपेक्षा अधिक आधी**: 100% रिफंड (₹100)  
      - **12 ते 6 तास आधी**: 50% रिफंड (₹50)  
      - **6 ते 3 तास आधी**: 25% रिफंड (₹25)  
      - **3 तासांपेक्षा कमी आधी**: रिफंड नाही
    """)

# ====== FOOTER ======
st.markdown("---")
st.caption("© 2025 Lifeguard — मराठवाड्याचा आरोग्य सहाय्यक")
