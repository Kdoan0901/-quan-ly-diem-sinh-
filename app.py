import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("Hệ thống quản lý điểm sinh viên")

# 1. Đọc dữ liệu (đổi lại đường dẫn/tên file cho khớp repo của bạn)
@st.cache_data
def load_data(file_path):
    return pd.read_csv(file_path)

uploaded_file = st.file_uploader("Tải file điểm (.csv hoặc .xlsx)", type=["csv", "xlsx"])

if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        dataframe = pd.read_csv(uploaded_file)
    else:
        dataframe = pd.read_excel(uploaded_file)
else:
    # Fallback nếu bạn có sẵn file trong repo GitHub
    dataframe = load_data("diem_sinh_vien.csv")

# Chuẩn hóa tên cột nếu cần (ưu tiên giữ đúng Điểm tổng kết & Xếp loại)
cols = list(dataframe.columns)

# --- MỤC 1: BẢNG ĐIỂM ---
st.subheader("Bảng điểm & xếp loại")
st.dataframe(dataframe, use_container_width=True)

# --- MỤC 2: TRA CỨU ĐIỂM SINH VIÊN ---
st.subheader("Tra cứu điểm sinh viên")
tu_khoa = st.text_input("Nhập họ tên hoặc MSSV để tìm kiếm", placeholder="VD: Kiều Doãn hoặc 051308010095")

if tu_khoa.strip():
    mask = pd.Series(False, index=dataframe.index)
    for col in cols:
        if any(k in col.lower() for k in ["tên", "ten", "mssv", "mã", "ma", "id"]):
            mask = mask | dataframe[col].astype(str).str.contains(tu_khoa.strip(), case=False, na=False)
    ket_qua = dataframe[mask]

    if ket_qua.empty:
        st.info("Không tìm thấy sinh viên phù hợp.")
    else:
        st.caption(f"Tìm thấy {len(ket_qua)} kết quả:")
        st.dataframe(ket_qua, use_container_width=True)

# --- MỤC 3: THỐNG KÊ LỚP ---
st.subheader("Thống kê lớp")

c1, c2, c3 = st.columns(3)
c1.metric("Sĩ số", len(dataframe))

if "Điểm tổng kết" in dataframe.columns:
    diem_tb = pd.to_numeric(dataframe["Điểm tổng kết"], errors="coerce").mean()
    c2.metric("Điểm trung bình", f"{diem_tb:.2f}" if pd.notna(diem_tb) else "N/A")
else:
    c2.metric("Điểm trung bình", "Chưa có cột")

if "Xếp loại" in dataframe.columns:
    top_loai = dataframe["Xếp loại"].mode()
    c3.metric("Xếp loại phổ biến", top_loai.iloc[0] if not top_loai.empty else "N/A")
else:
    c3.metric("Xếp loại phổ biến", "Chưa có cột")

col_chart1, col_chart2 = st.columns(2)

if "Điểm tổng kết" in dataframe.columns:
    with col_chart1:
        fig, ax = plt.subplots()
        diem_num = pd.to_numeric(dataframe["Điểm tổng kết"], errors="coerce").dropna()
        ax.hist(diem_num, bins=10, edgecolor="black")
        ax.set_title("Phân bố Điểm tổng kết")
        ax.set_xlabel("Điểm tổng kết")
        ax.set_ylabel("Số sinh viên")
        st.pyplot(fig)

if "Xếp loại" in dataframe.columns:
    with col_chart2:
        fig2, ax2 = plt.subplots()
        counts = dataframe["Xếp loại"].value_counts()
        ax2.barh(counts.index.astype(str), counts.values)
        ax2.invert_yaxis()
        ax2.set_title("Thống kê Xếp loại")
        ax2.set_xlabel("Số lượng")
        st.pyplot(fig2)

st.divider()
st.caption("Thực hiện: Dương Thị Kiều Doãn - MSSV: 051308010095")
