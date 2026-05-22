import streamlit as st

# 앱 제목 설정
st.title("🚚 배송비 안내 및 결제 금액 계산기")
st.subheader("정기 회원 여부와 주문 금액을 입력해주세요.")

st.divider()  # 시각적인 구분선

# 1. 정기 회원 여부 입력 (라디오 버튼)
# '예'를 선택하면 True, '아니오'를 선택하면 False를 반환하도록 설정
is_member = st.radio(
    "정기 회원입니까?",
    options=["예 (배송비 면제)", "아니오 (배송비 3,000원 부과)"],
    index=1  # 기본값을 '아니오'로 설정
)

# 2. 주문 금액 입력 (숫자 입력창)
total_price = st.number_input(
    "주문 금액은 얼마입니까? (원)", 
    min_value=0, 
    value=0, 
    step=1000
)

st.divider()

# 3. 배송비 및 총 결제 금액 계산 로직
if st.button("결제 금액 계산하기", type="primary"):
    if "예" in is_member:
        shipping_fee = 0
        st.info("💡 정기 회원으로 배송비가 면제됩니다.")
    else:
        shipping_fee = 3000
        st.warning("⚠️ 일반 회원으로 배송비 3,000원이 부과됩니다.")
    
    # 최종 금액 계산
    final_price = total_price + shipping_fee
    
    # 결과 출력 (천 단위 콤마 추가로 가독성 높임)
    st.success(f"💰 **총 결제 금액은 {final_price:,}원 입니다.**")