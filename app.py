import streamlit as st
import pandas as pd

# 頁面基本設定
st.set_page_config(page_title="班級飲料團購統計", page_icon="🧋", layout="centered")

st.title("🧋 班級飲料團購統計系統")
st.markdown("請在下方填寫你的飲料訂單，送出後系統會自動統計總杯數與總金額！")

# 初始化 Session State 來儲存訂單資料（讓網頁重新整理時資料不會馬上不見）
if "orders" not in st.session_state:
    st.session_state.orders = []

# --- 區塊 1：登記訂單表單 ---
st.subheader("📝 登記新訂單")
with st.form("order_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("訂購人姓名 *", placeholder="例如：王小明")
        drink = st.text_input("飲料品項 *", placeholder="例如：珍珠奶茶")
        price = st.number_input("單價 (元) *", min_value=0, max_value=500, value=50, step=5)
    with col2:
        sugar = st.selectbox("甜度", ["正常糖", "少糖", "半糖", "微糖", "一分糖", "無糖"])
        ice = st.selectbox("冰塊", ["正常冰", "少冰", "微冰", "去冰", "完全去冰", "溫", "熱"])
        note = st.text_input("備註 (選填)", placeholder="例如：加椰果、波霸")

    submitted = st.form_submit_button("➕ 加入訂單", use_container_width=True)

    if submitted:
        if not name.strip() or not drink.strip():
            st.error("⚠️ 「姓名」與「飲料品項」為必填欄位，請重新輸入！")
        else:
            st.session_state.orders.append({
                "姓名": name.strip(),
                "飲料品項": drink.strip(),
                "甜度": sugar,
                "冰塊": ice,
                "金額": price,
                "備註": note.strip()
            })
            st.success(f"✅ 已成功加入 {name} 的「{drink}」！")

st.divider()

# --- 區塊 2：統計數據與訂單明細 ---
st.subheader("📊 團購統計與明細")

if len(st.session_state.orders) > 0:
    df = pd.DataFrame(st.session_state.orders)

    # 計算總杯數與總金額
    total_cups = len(df)
    total_amount = df["金額"].sum()

    # 顯示數據卡片
    m1, m2 = st.columns(2)
    m1.metric("🥤 總杯數", f"{total_cups} 杯")
    m2.metric("💰 總金額", f"${total_amount} 元")

    # 顯示訂單表格
    st.dataframe(df, use_container_width=True)

    # 進階小功能：下載 CSV 與清除資料
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        csv = df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📥 下載訂單明細 (CSV)",
            data=csv,
            file_name="class_drink_orders.csv",
            mime="text/csv",
            use_container_width=True
        )
    with col_btn2:
        if st.button("🗑️ 清空所有訂單", type="secondary", use_container_width=True):
            st.session_state.orders = []
            st.rerun()
else:
    st.info("目前還沒有任何訂單，快來當第一個點飲料的人吧！")
