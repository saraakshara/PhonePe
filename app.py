import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date, timedelta

st.set_page_config(page_title="PhonePe Plus", page_icon="💜", layout="wide")
st.markdown("""
<style>
/* Explicit high-contrast palette: Streamlit theme defaults can otherwise make text white on a pale background. */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: #faf8fc !important;
    color: #241b2b !important;
}
.stApp p, .stApp label, .stApp li, .stApp span, .stApp div,
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5,
[data-testid="stMetricLabel"], [data-testid="stMetricValue"],
[data-testid="stCaptionContainer"], [data-testid="stMarkdownContainer"] {
    color: #241b2b;
}
[data-testid="stSidebar"] {
    background: #f0e6fa !important;
}
[data-testid="stSidebar"] * {
    color: #30203d !important;
}
[data-testid="stSidebar"] [aria-checked="true"] * {
    color: #5F259F !important;
    font-weight: 700;
}
.hero {
    background: linear-gradient(120deg,#5F259F,#9460C8);
    color: #ffffff !important;
    padding: 28px 32px;
    border-radius: 18px;
    margin-bottom: 18px;
}
.hero h1, .hero p { color: #ffffff !important; }
div.stButton>button {
    border-radius: 10px;
    color: #ffffff !important;
    background: #5F259F !important;
    border: 1px solid #5F259F !important;
}
div.stButton>button p { color: #ffffff !important; }
[data-testid="stDataFrame"], [data-testid="stTable"] {
    color: #241b2b !important;
}
[data-testid="stAlert"] p { color: #241b2b !important; }
[data-testid="stAlert"] {
    background: #eee7f7 !important;
    border: 1px solid #d8c7eb !important;
}
[data-testid="stAlert"] * {
    color: #30203d !important;
}
[data-testid="stMetricDelta"] {
    background: #176b4b !important;
    border-radius: 999px !important;
    padding: 3px 9px !important;
}
[data-testid="stMetricDelta"] * {
    color: #ffffff !important;
}
[data-testid="stMetricDelta"] svg {
    fill: #ffffff !important;
}
</style>
""",unsafe_allow_html=True)

if "budget" not in st.session_state: st.session_state.budget=12000
if "goal" not in st.session_state: st.session_state.goal=50000
if "saved" not in st.session_state: st.session_state.saved=12500
if "family_limit" not in st.session_state: st.session_state.family_limit=20000

data=[
("2026-12-01","Groceries","FreshMart",1450),("2026-12-02","Food","Cafe Coffee",420),
("2026-12-03","Travel","Metro & Cab",680),("2026-12-04","Bills","Electricity",1650),
("2026-12-05","Shopping","Lifestyle Store",2190),("2026-12-06","Food","Food Court",560),
("2026-12-07","Entertainment","Movie Tickets",750),("2026-12-08","Groceries","Daily Needs",980),
("2026-12-09","Travel","Fuel",1200),("2026-12-10","Bills","Mobile Recharge",399),
("2026-12-11","Health","Pharmacy",620),("2026-12-12","Food","Restaurant",890),
("2026-12-13","Shopping","Online Store",1799),("2026-12-14","Groceries","Supermarket",1320)]
df=pd.DataFrame(data,columns=["Date","Category","Merchant","Amount"])
df["Date"]=pd.to_datetime(df["Date"])
spent=int(df.Amount.sum()); income=42000

with st.sidebar:
    st.markdown("## 💜 PhonePe Plus")
    st.caption("Money, made smarter")
    page=st.radio("Navigate",["Home","Expense Manager","Savings & Investments","PhonePe Family","Plus Membership"])
    st.divider()
    st.caption("Independent student concept • Demo data only")

def hero(title,sub):
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{sub}</p></div>',unsafe_allow_html=True)
def metric(label,value,caption=""):
    st.metric(label,value,help=caption)

if page=="Home":
    hero("Your money. Your goals. One place.","PhonePe Plus — an optional membership to manage, grow and plan your money.")
    st.subheader("Your monthly snapshot")
    a,b,c,d=st.columns(4)
    a.metric("Monthly income",f"₹{income:,}")
    b.metric("Total spending",f"₹{spent:,}")
    c.metric("Available balance",f"₹{income-spent:,}")
    d.metric("Savings goal",f"₹{st.session_state.saved:,}",f"of ₹{st.session_state.goal:,}")
    left,right=st.columns([1.2,1])
    with left:
        st.subheader("Where your money goes")
        cat=df.groupby("Category",as_index=False).Amount.sum()
        st.plotly_chart(px.pie(cat,names="Category",values="Amount",hole=.55,template="plotly_white"),use_container_width=True)
    with right:
        st.subheader("Three ways PhonePe Plus helps")
        st.markdown("**📊 Manage Money**\n\nUnderstand spending, set budgets and receive alerts.\n\n**🌱 Grow Money**\n\nTrack savings goals and explore financial products.\n\n**👨‍👩‍👧 Manage Family Money**\n\nPlan household budgets and remember bills.")
        st.info("Basic payments remain free. PhonePe Plus is an optional concept.")
    st.subheader("Recent activity")
    st.dataframe(df.sort_values("Date",ascending=False).head(6),use_container_width=True,hide_index=True)

elif page=="Expense Manager":
    hero("Expense Manager","See your spending clearly and stay within the budget you choose.")
    a,b,c=st.columns(3)
    a.metric("Spent this month",f"₹{spent:,}")
    b.metric("Monthly budget",f"₹{st.session_state.budget:,}")
    c.metric("Budget remaining",f"₹{st.session_state.budget-spent:,}")
    new=st.number_input("Set monthly budget (₹)",1000,500000,st.session_state.budget,step=500)
    if st.button("Save budget",type="primary"):
        st.session_state.budget=int(new); st.success("Budget updated.")
    st.progress(min(spent/max(st.session_state.budget,1),1),text=f"{spent/max(st.session_state.budget,1):.0%} of budget used")
    if spent>st.session_state.budget: st.warning("You have crossed your budget. Review non-essential spending.")
    elif spent>=st.session_state.budget*.8: st.warning("You are close to your budget limit.")
    else: st.success("You are within your monthly budget.")
    l,r=st.columns(2)
    with l:
        st.subheader("Spending by category")
        cat=df.groupby("Category",as_index=False).Amount.sum()
        st.plotly_chart(px.bar(cat,x="Category",y="Amount",color="Category",template="plotly_white"),use_container_width=True)
    with r:
        st.subheader("Transactions")
        st.dataframe(df,use_container_width=True,hide_index=True)
    st.caption("Saving suggestions: review recurring subscriptions, compare discretionary purchases and set category-wise limits.")

elif page=="Savings & Investments":
    hero("Savings & Investments","Turn small, consistent steps into progress towards your goals.")
    l,r=st.columns(2)
    with l:
        goal=st.number_input("Savings goal (₹)",1000,10000000,st.session_state.goal,step=1000)
        saved=st.number_input("Saved so far (₹)",0,10000000,st.session_state.saved,step=500)
        if st.button("Update savings goal",type="primary"):
            st.session_state.goal=int(goal); st.session_state.saved=int(saved); st.success("Goal updated.")
        pct=min(saved/max(goal,1),1)
        st.progress(pct,text=f"{pct:.0%} of your goal")
        st.metric("Still to save",f"₹{max(goal-saved,0):,}")
    with r:
        st.subheader("Explore financial goals")
        st.markdown("- **Emergency fund:** Prepare for unexpected expenses.\n- **Education:** Save for a course or qualification.\n- **Travel:** Plan for a future trip.\n- **Long-term wealth:** Learn about diversified options.")
        st.info("Suggestions should consider goals, time horizon, risk profile and suitability.")
    st.subheader("Illustrative learning cards")
    a,b,c=st.columns(3)
    a.markdown("**Recurring deposit**\n\nExplore regular bank saving.")
    b.markdown("**Mutual funds**\n\nUnderstand market-linked risks and scheme documents.")
    c.markdown("**Fixed deposit**\n\nCompare rates, tenure and liquidity.")
    st.warning("Demo only: no investment advice, live listings, transactions or return projections.")

elif page=="PhonePe Family":
    hero("PhonePe Family","Bring household budgets and bill reminders together.")
    l,r=st.columns(2)
    with l:
        limit=st.number_input("Monthly family spending limit (₹)",1000,500000,st.session_state.family_limit,step=500)
        family_spent=14350
        st.metric("Household spending so far",f"₹{family_spent:,}")
        st.metric("Remaining family budget",f"₹{limit-family_spent:,}")
        st.progress(min(family_spent/max(limit,1),1),text=f"{family_spent/max(limit,1):.0%} used")
        if st.button("Save family budget",type="primary"):
            st.session_state.family_limit=int(limit); st.success("Family budget updated.")
    with r:
        st.subheader("Upcoming bill reminders")
        bills=pd.DataFrame([("Electricity",date.today()+timedelta(days=3),1650),("Internet",date.today()+timedelta(days=6),999),("Mobile plan",date.today()+timedelta(days=10),499)],columns=["Bill","Due date","Estimated amount (₹)"])
        st.dataframe(bills,use_container_width=True,hide_index=True)
    st.subheader("Example family members")
    st.dataframe(pd.DataFrame([("You","Owner","Manage budget"),("Family member 1","Member","View shared budget"),("Family member 2","Member","View shared budget")],columns=["Profile","Role","Access"]),use_container_width=True,hide_index=True)
    st.caption("A real product would require explicit consent and privacy controls.")

else:
    hero("PhonePe Plus","More clarity and control over your money — with an optional membership.")
    l,r=st.columns([1.1,1])
    with l:
        st.subheader("Plus includes")
        st.markdown("- Automatic expense categorisation\n- Monthly spending reports\n- Budget limits and alerts\n- Savings goal tracking\n- Family budget tools and bill reminders\n- Educational financial product discovery")
        st.caption("Basic UPI and payment services remain free in this concept.")
    with r:
        st.markdown("### Illustrative subscription price")
        st.markdown("# ₹49 / month")
        st.caption("Example price for prototype testing only — not an actual PhonePe plan.")
        plan=st.radio("Choose a demo plan",["Monthly — ₹49","Annual — ₹499"])
        if st.button("Preview membership",type="primary"):
            st.success(f"You selected {plan}. No payment will be collected.")
    st.subheader("What success could look like")
    a,b,c,d=st.columns(4)
    a.metric("Subscription conversion","↑","More users choose Plus")
    b.metric("ARPU","↑","Higher average revenue per user")
    c.metric("Retention","↑","More ongoing product value")
    d.metric("Churn","↓","Fewer cancellations")
    st.info("Product hypothesis: useful money-management features can create recurring revenue and improve engagement.")

st.divider()
st.caption("PhonePe Plus is an independent student concept prototype. It is not affiliated with, endorsed by, or operated by PhonePe. All figures, transactions, pricing and family details are fictional demo data.")
