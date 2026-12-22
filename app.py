
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)
data = {
    "Họ tên": [
        "Nguyễn Văn An",
        "Trần Thị Bình",
        "Lê Minh Chi",
        "Phạm Quốc Dung",
        "Hoàng Thu Hà",
        "Vũ Ngọc Lan",
        "Đặng Minh",
        "Bùi Thanh Nam",
        "Đỗ Văn Phúc",
        "Nguyễn Thị Trang"
    ],

    "Chuyên cần": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giữa kỳ": [7, 8, 6, 9, 8, 7, 9, 8, 7, 9],
    "Cuối kỳ": [8, 9, 7, 9, 8, 6, 10, 8, 8, 10]
}

df = pd.DataFrame(data)
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
).round(2)
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)
st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm học tập.")
st.header("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)
st.header("2. Thống kê kết quả học tập")

cao_nhat = df.loc[df["Tổng kết"].idxmax()]
thap_nhat = df.loc[df["Tổng kết"].idxmin()]
trung_binh = df["Tổng kết"].mean()
so_dat = (df["Tổng kết"] >= 5).sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Điểm trung bình", round(trung_binh, 2))
c2.metric("Điểm cao nhất", cao_nhat["Tổng kết"])
c3.metric("Điểm thấp nhất", thap_nhat["Tổng kết"])
c4.metric("Số sinh viên đạt", f"{so_dat}/10")

st.write("Sinh viên cao nhất:", cao_nhat["Họ tên"])
st.write("Sinh viên thấp nhất:", thap_nhat["Họ tên"])
st.header("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Họ tên"]
)

sv = df[df["Họ tên"] == ten_sv].iloc[0]

st.subheader("Kết quả học tập: " + ten_sv)

col1, col2, col3 = st.columns(3)

col1.metric("Chuyên cần", sv["Chuyên cần"])
col2.metric("Giữa kỳ", sv["Giữa kỳ"])
col3.metric("Cuối kỳ", sv["Cuối kỳ"])

st.write("Điểm tổng kết:", sv["Tổng kết"])
st.write("Xếp loại:", sv["Xếp loại"])
st.header("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 5))

ax.bar(df["Họ tên"], df["Tổng kết"])

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)
st.divider()

st.caption("Người thực hiện: Nguyễn Minh Đức | MSSV: NHẬP_MSSV_CỦA_BẠN")
