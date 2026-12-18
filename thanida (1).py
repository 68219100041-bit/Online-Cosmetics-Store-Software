import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Beauty Shop Online",
    page_icon="💄",
)

#รายการสินค้าและราคา
prices = {
    "ลิปสติก":129,
    "แป้งพัฟ":199,
    "ครีมบำรุง":259
}

#ส่วนหัวเว็บไซต์
st.title("💄 Beauty Shop online")
st.write("ยินดีต้อนรับเข้าสู่ร้านขายเครื่องสำอางออนไลน์")

st.divider()

#แสดงสินค้า
st.subheader("รายการสินค้า")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ลิปสติก")
  st.write("129 บาท")

with col2:
  st.info("แป้งพัฟ")
  st.write("199 บาท")

with col3:
  st.info("ครีมบำรุง")
  st.write("259 บาท")

st.divider()

#ระบบสั่งซื้อสินค้า
st.header("สั่งซื้อสินค้า")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกสินค้า",
    ["ลิปสติก","แป้งพัฟ","ครีมบำรุง"]
)
quantity = st.number_input(
    "จำนวนสินค้า",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคา
price = producs[ticket]
total = price * quantity

st.write(f"ราคาต่อชิ้น: ",price,"บาท")
st.write("จำนวน: ",quantity,"ชิ้น")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("สินค้า:",product)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อชิ้น:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("Beauty Shop online")
