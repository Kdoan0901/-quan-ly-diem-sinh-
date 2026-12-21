import streamlit
import pandas
import matplotlib.pyplot
streamlit.title("QUẢN LÝ ĐIỂM SINH VIÊN")
# 1. Tạo frame
hoten = ["Mai Duy Chí Bảo", "Trần Đại Thành Công", "Hà Phúc Gia Gia", "Biện Vũ Khải", "Nguyễn Thị Ngọc Linh", "Lê Thảo My", "Đỗ Phương Thảo", "Phạm Thanh Tuấn Tú", "Võ Anh Vy", "Cao Bảo Yến"]
chuyencan = [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.5, 9.5]
giuaky = [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0]
cuoiky = [8.0, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.5]
dataframe = pandas.DataFrame({"Họ và tên": hoten, "Điểm chuyên cần": chuyencan, "Điểm giữa kỳ": giuaky, "Điểm cuối kỳ": cuoiky})
# 2. Tính điểm tổng kết
tongket = []
for i in range(10):
    diemtong = round(chuyencan[i] * 0.2 + giuaky[i] * 0.3 + cuoiky[i] * 0.5, 1)
    tongket.append(diemtong)
dataframe["Tong_ket"] = tongket
# 3. Xếp loại
xeploai = []
for i in range(10):
    if tongket[i] >= 8.5:
        xeploai.append("Giỏi")
    elif tongket[i] >= 7.0:
        xeploai.append("Khá")
    elif tongket[i] >= 5.0:
        xeploai.append("Trung bình")
    else:
        xeploai.append("Yếu")
dataframe["Xep_loai"] = xeploai
dataframe_hienthi = dataframe.rename(columns={
    "Tong_ket": "Điểm tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(dataframe_hienthi)
# 4. Thống kê
tong = 0
sodat = 0
caonhat = tongket[0]
thapnhat = tongket[0]
tencao = hoten[0]
tenthap = hoten[0]
for i in range(10):
    tong = tong + tongket[i]
    if tongket[i] >= 5.0: sodat = sodat + 1
    if tongket[i] > caonhat: caonhat = tongket[i]; tencao = hoten[i]
    if tongket[i] < thapnhat: thapnhat = tongket[i]; tenthap = hoten[i]
tblop = round(tong / 10, 2)
st.write("Điểm trung bình lớp:", tblop)
st.write("Cao nhất:", tencao, "-", caonhat)
st.write("Thấp nhất:", tenthap, "-", thapnhat)
st.write("Số sinh viên đạt:", sodat)
tenchon = st.selectbox("Chọn sinh viên để xem điểm:", hoten)
vitri = hoten.index(tenchon)
st.write("Điểm chuyên cần:", chuyencan[vitri])
st.write("Điểm giữa kỳ:", giuaky[vitri])
st.write("Điểm cuối kỳ:", cuoiky[vitri])
st.write("Điểm tổng kết:", tongket[vitri])
st.write("Xếp loại:", xeploai[vitri])
# 5. Trực quan hóa
matplotlib.pyplot.figure(figsize=(10, 5))
matplotlib.pyplot.barh(hoten, tongket)
matplotlib.pyplot.gca().invert_yaxis()
matplotlib.pyplot.title("Biểu đồ điểm tổng kết của 10 sinh viên")
matplotlib.pyplot.xlabel("Điểm tổng kết")
matplotlib.pyplot.ylabel("Họ và tên")
matplotlib.pyplot.xlim(0, 10)
st.pyplot(matplotlib.pyplot.gcf())
st.markdown("<p style='font-size: 12px; color: gray;'>Người tạo ứng dụng: Dương Thị Kiều Doãn - MSSV: 051308010095</p>", unsafe_allow_html=True)
