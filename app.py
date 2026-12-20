import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng hỗ trợ quản lý và theo dõi kết quả học tập của sinh viên.")
data = {"Họ và tên": ["Nguyễn Ngọc Anh","Trần Thị Bình","Lê Minh Chi","Phạm Quốc Dũng","Hoàng Thu Hà","Nguyễn Thị Lan","Trần Văn Minh","Lê Hoàng Nam","Phạm Minh Phúc","Đỗ Thị Trang"],
    "Điểm chuyên cần": [9, 8, 10, 7, 9, 8, 10, 7.5, 9, 10],
    "Điểm giữa kỳ": [8, 7.5, 9, 8, 8.5, 7, 9, 8, 7.5, 9.5],
    "Điểm cuối kỳ": [8.5, 9, 8, 7.5, 9, 6.5, 9.5, 8, 8.5, 9]}
df = pd.DataFrame(data)
df.index = range(1, 11)
df["Tong_ket"] = (df["Điểm chuyên cần"] * 0.2 + df["Điểm giữa kỳ"] * 0.3 + df["Điểm cuối kỳ"] * 0.5).round(2)
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"
df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
st.subheader("1. BẢNG ĐIỂM SINH VIÊN")
st.dataframe(df[["Họ và tên","Điểm chuyên cần","Điểm giữa kỳ","Điểm cuối kỳ","Tong_ket","Xep_loai"]],
    use_container_width=True)
st.subheader("2. THỐNG KÊ KẾT QUẢ HỌC TẬP")
diem_trung_binh = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()
st.write(f"Điểm trung bình lớp: {diem_trung_binh:.2f}")
st.write(
    f"Sinh viên cao nhất: {sinh_vien_cao_nhat['Họ và tên']} "
    f"{sinh_vien_cao_nhat['Tong_ket']}")
st.write(
    f"Sinh viên thấp nhất: {sinh_vien_thap_nhat['Họ và tên']} "
    f"{sinh_vien_thap_nhat['Tong_ket']}")
st.write(f"Số sinh viên đạt: {so_sinh_vien_dat}/10")
st.subheader("3. BIỂU ĐỒ ĐIỂM TỔNG KẾT")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ và tên"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig)
st.subheader("4. TRA CỨU ĐIỂM SINH VIÊN")
ten_sinh_vien = st.selectbox(
    "Chọn sinh viên:",
    df["Họ và tên"])
sinh_vien = df[df["Họ và tên"] == ten_sinh_vien].iloc[0]
st.write("### KẾT QUẢ HỌC TẬP")
st.write("Điểm chuyên cần:", sinh_vien["Điểm chuyên cần"])
st.write("Điểm giữa kỳ:", sinh_vien["Điểm giữa kỳ"])
st.write("Điểm cuối kỳ:", sinh_vien["Điểm cuối kỳ"])
st.write("Điểm tổng kết:", sinh_vien["Tong_ket"])
st.write("Xếp loại:", sinh_vien["Xep_loai"])
st.markdown("---")
st.caption("Người tạo ứng dụng: Nguyễn Xuân Bảo Ngọc")
st.caption("MSSV: 051308010129")
