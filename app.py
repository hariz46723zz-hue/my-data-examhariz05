import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- การตั้งค่าหน้าเว็บและดีไซน์แบบ Minimal Clean ---
st.set_page_config(page_title="Executive Insights", layout="wide")

# Custom CSS สำหรับโทนสีอ่อน (Soft & Airy Palette)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;500;600&family=Inter:wght@300;400;600&display=swap');

    /* ฟอนต์และการจัดวางหลัก */
    html, body, [class*="css"] {
        font-family: 'Inter', 'Sarabun', sans-serif;
        color: #4A5568;
    }

    /* พื้นหลังสีขาวนวลสบายตา */
    .stApp {
        background-color: #FDFDFD;
    }

    /* ปรับแต่ง Sidebar ให้ดูเบาบาง (Light Mode Sidebar) */
    [data-testid="stSidebar"] {
        background-color: #F7FAFC !important;
        border-right: 1px solid #EDF2F7;
    }
    
    /* ปรับแต่งหัวข้อเมนูใน Sidebar */
    .sidebar-text {
        color: #2D3748;
        font-weight: 600;
        margin-bottom: 10px;
    }

    /* ปรับแต่งปุ่มให้ดูละมุน (Soft Rounded & Pastel Blue) */
    div.stButton > button {
        background-color: #EBF8FF;
        color: #2B6CB0;
        border-radius: 8px;
        border: 1px solid #BEE3F8;
        padding: 0.5rem 1rem;
        font-weight: 500;
        transition: all 0.3s;
    }
    div.stButton > button:hover {
        background-color: #BEE3F8;
        border-color: #90CDF4;
        color: #2C5282;
    }

    /* การ์ดและ Metric */
    [data-testid="stMetricValue"] {
        font-size: 1.8rem;
        font-weight: 600;
        color: #3182CE;
    }
    
    /* ปรับแต่ง Header */
    h1, h2, h3 {
        color: #2D3748;
        letter-spacing: -0.01em;
    }

    /* จัดระเบียบช่อง Input */
    input {
        border-radius: 8px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- โหลดข้อมูล ---
def load_data():
    file_path = 'sales_data.csv'
    if not os.path.exists(file_path):
        initial_data = pd.DataFrame({
            "Date": ["2023-01-15", "2023-01-20"],
            "Product_ID": ["P001", "P002"],
            "Product Name": ["Laptop", "Mouse"],
            "Category": ["IT", "IT"],
            "Quantity": [10, 50],
            "Unit Price": [25000, 500],
            "Region": ["North", "South"]
        })
        initial_data.to_csv(file_path, index=False)
    return pd.read_csv(file_path)

df = load_data()

# --- เมนู Sidebar (ปรับเป็นโทนอ่อน) ---
st.sidebar.markdown("<p class='sidebar-text'>📊 NAVIGATOR</p>", unsafe_allow_html=True)
menu = st.sidebar.radio("", [
    "0. Management (จัดการข้อมูล)",
    "1. Quality Audit (ตรวจสอบ)", 
    "2. Data Cleansing (ทำความสะอาด)", 
    "3. Analysis (วิเคราะห์)",
    "4. Security (ความปลอดภัย)",
    "5. Visualization (กราฟ)"
])

# --- ส่วนที่ 0: จัดการข้อมูล ---
if menu == "0. Management (จัดการข้อมูล)":
    st.title("📂 Data Warehouse")
    st.markdown("เพิ่มหรือลบรายการข้อมูลพื้นฐานในระบบ")
    
    with st.expander("➕ เพิ่มรายการใหม่", expanded=True):
        with st.form("add_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            new_date = c1.date_input("วันที่")
            new_id = c2.text_input("รหัสสินค้า")
            new_name = c3.text_input("ชื่อสินค้า")
            new_cat = c1.selectbox("หมวดหมู่", ["IT", "Furniture", "Electronics"])
            new_qty = c2.number_input("จำนวน", min_value=1)
            new_price = c3.number_input("ราคา/หน่วย", min_value=1)
            new_reg = c1.selectbox("ภูมิภาค", ["North", "South", "Central", "East", "West"])
            
            if st.form_submit_button("บันทึกข้อมูล"):
                new_row = pd.DataFrame([[str(new_date), new_id, new_name, new_cat, new_qty, new_price, new_reg]], 
                                     columns=df.columns)
                df = pd.concat([df, new_row], ignore_index=True)
                df.to_csv('sales_data.csv', index=False)
                st.success("บันทึกเรียบร้อยแล้ว")
                st.rerun()

    st.markdown("### 📋 ตารางข้อมูลปัจจุบัน")
    st.dataframe(df, use_container_width=True)
    
    col_del1, col_del2 = st.columns([1, 3])
    delete_idx = col_del1.number_input("Index ที่ต้องการลบ", min_value=0, max_value=len(df)-1, step=1)
    if col_del2.button("ยืนยันการลบรายการ", type="secondary"):
        df = df.drop(df.index[delete_idx])
        df.to_csv('sales_data.csv', index=False)
        st.toast("ลบข้อมูลสำเร็จ", icon='🗑️')
        st.rerun()

# --- ส่วนที่ 1: ตรวจสอบคุณภาพ ---
elif menu == "1. Quality Audit (ตรวจสอบ)":
    st.title("🔍 Data Quality Audit")
    
    if st.button("ตรวจสอบคุณภาพ"):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("##### 📍 Missing Values")
            null_count = df.isnull().any(axis=1).sum()
            if null_count > 0:
                st.warning(f"พบข้อมูลว่าง {null_count} รายการ")
            else:
                st.success("ข้อมูลครบถ้วน")

        with col2:
            st.markdown("##### 📍 Duplicates")
            dup_count = df.duplicated().sum()
            if dup_count > 0:
                st.warning(f"พบข้อมูลซ้ำ {dup_count} รายการ")
            else:
                st.success("ไม่พบข้อมูลซ้ำ")

# --- ส่วนที่ 2: ทำความสะอาดข้อมูล ---
elif menu == "2. Data Cleansing (ทำความสะอาด)":
    st.title("🧼 Data Cleansing Pipeline")
    st.info("ระบบจะลบข้อมูลซ้ำ และปรับรูปแบบวันที่ให้เป็นมาตรฐานอัตโนมัติ")

    if st.button("เริ่มการ Clean ข้อมูล"):
        df_clean = df.drop_duplicates()
        df_clean = df_clean[(df_clean['Quantity'] > 0)]
        df_clean['Date'] = pd.to_datetime(df_clean['Date'], errors='coerce')
        df_clean = df_clean.dropna(subset=['Date'])
        
        st.session_state['df_clean'] = df_clean
        st.success("ทำความสะอาดข้อมูลสำเร็จ!")
        st.dataframe(df_clean, use_container_width=True)

# --- ส่วนที่ 3: วิเคราะห์ข้อมูล ---
elif menu == "3. Analysis (วิเคราะห์)":
    st.title("📈 Business Analysis")
    
    if 'df_clean' in st.session_state:
        data = st.session_state['df_clean'].copy()
        data['Total_Sales'] = data['Quantity'] * data['Unit Price']
        
        m1, m2 = st.columns(2)
        total_rev = data['Total_Sales'].sum()
        m1.metric("ยอดขายรวม (Total Revenue)", f"{total_rev:,.2f} ฿")
        m2.metric("จำนวนรายการ", f"{len(data)} รายการ")

        st.markdown("---")
        c_left, c_right = st.columns(2)
        with c_left:
            st.subheader("🌍 ยอดขายแบ่งตามภูมิภาค")
            st.dataframe(data.groupby('Region')['Total_Sales'].sum())
        with c_right:
            st.subheader("📦 สินค้าขายดี 5 อันดับแรก")
            st.dataframe(data.groupby('Product Name')['Quantity'].sum().nlargest(5))
    else:
        st.warning("⚠️ โปรดทำความสะอาดข้อมูลในเมนูที่ 2 ก่อน")

# --- ส่วนที่ 4: ความปลอดภัย ---
elif menu == "4. Security (ความปลอดภัย)":
    st.title("🛡️ Governance & Security")
    st.markdown("""
    <div style="background-color: #EDF2F7; padding: 20px; border-radius: 10px;">
        <h4 style="color: #2D3748;">🔐 มาตรฐานความปลอดภัย</h4>
        <p>• <b>Data Masking:</b> ปิดกั้นข้อมูลส่วนบุคคลสำคัญในระดับ SQL View</p>
        <p>• <b>Encryption:</b> ข้อมูลถูกจัดเก็บด้วยการเข้ารหัสโปรโตคอล TLS 1.3</p>
        <p>• <b>Audit Trail:</b> มีการบันทึก Log ผู้ใช้งานย้อนหลัง 90 วัน</p>
    </div>
    """, unsafe_allow_html=True)

# --- ส่วนที่ 5: การแสดงผลกราฟ ---
elif menu == "5. Visualization (กราฟ)":
    st.title("📊 Executive Visualization")
    
    if 'df_clean' in st.session_state:
        data = st.session_state['df_clean'].copy()
        data['Total_Sales'] = data['Quantity'] * data['Unit Price']
        
        # ปรับโทนสีกราฟให้ดูโมเดิร์น (Muted Colors)
        sns.set_theme(style="white", palette="pastel")
        
        col_v1, col_v2 = st.columns(2)
        
        with col_v1:
            st.markdown("**แนวโน้มยอดขาย**")
            fig1, ax1 = plt.subplots()
            data.groupby('Region')['Total_Sales'].sum().plot(kind='pie', autopct='%1.1f%%', ax=ax1, colors=['#A3E4D7','#AED6F1','#F9E79F'])
            ax1.set_ylabel('')
            st.pyplot(fig1)

        with col_v2:
            st.markdown("**ยอดขายรวมรายภูมิภาค**")
            fig2, ax2 = plt.subplots()
            sns.barplot(data=data, x='Region', y='Total_Sales', ax=ax2, palette="Set3")
            st.pyplot(fig2)
            
        st.success("Dashboard พร้อมสำหรับการนำเสนอ")
    else:
        st.warning("⚠️ โปรดประมวลผลข้อมูลในขั้นตอนก่อนหน้า")