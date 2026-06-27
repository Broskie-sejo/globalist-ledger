import streamlit as st

# Setup the app page layout
st.set_page_config(page_title="Globalist Ledger", page_icon="💰", layout="centered")

st.title("💰 The Nairobi Globalist Ledger")
st.markdown("Turn daily casual shifts into long-term compounding assets.")
st.markdown("---")

# 1. User Inputs
income = st.number_input("Enter Today's Income (KSh):", min_value=0.0, value=0.0, step=50.0)
carried_deficit = st.number_input("Enter Yesterday's Carried Deficit (KSh):", min_value=0.0, value=0.0, step=50.0)

SURVIVAL_FLOOR = 350.0

# 2. Trigger Button
if st.button("Calculate Daily Split", type="primary"):
    
    # Core Logic Calculation
    net_surplus = max(0.0, income - carried_deficit - SURVIVAL_FLOOR)
    new_deficit = max(0.0, SURVIVAL_FLOOR + carried_deficit - income)
    
    future_vision = net_surplus * 0.45
    emergency_fund = net_surplus * 0.45
    sanity_fund = net_surplus * 0.10
    
    st.markdown("### 📊 Daily Dashboard Summary")
    
    # Display clean metric cards side-by-side
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Net Surplus Available", value=f"{net_surplus:,.2f} KSh")
    with col2:
        if new_deficit > 0:
            st.metric(label="New Carried Deficit", value=f"{new_deficit:,.2f} KSh")
        else:
            st.metric(label="New Carried Deficit", value="0.00 KSh")
            
    st.markdown("---")
    st.markdown("#### 🎯 Physical Distribution Plan")
    
    # Render stylized output blocks
    st.success(f"📂 **FUTURE VISION (45%):** {future_vision:,.2f} KSh → Project Savings")
    st.warning(f"🛡️ **EMERGENCY SHIELD (45%):** {emergency_fund:,.2f} KSh → Locked Account")
    st.info(f"☕ **SANITY FUND (10%):** {sanity_fund:,.2f} KSh → Main Balance")
