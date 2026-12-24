import pandas as pd
import streamlit as st

st.set_page_config(page_title="Finance Analyzer", page_icon="💰")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #0f172a, #1e3a8a, #581c87);}
.header {background: linear-gradient(90deg, #06b6d4, #8b5cf6); padding: 24px;
         border-radius: 16px; text-align: center; margin-bottom: 20px;}
.header h1 {color: white; margin: 0; padding: 0;}
.header p {color: white; margin: 8px 0 0;}
.footer {text-align: center; margin-top: 40px; padding-top: 16px;
         border-top: 1px solid #64748b; color: #cbd5e1;}
.footer a {color: #67e8f9;}
[data-testid="stForm"] {background: rgba(255,255,255,0.08); border-radius: 16px;}
</style>
<div class="header">
  <h1>💰 Finance Analyzer</h1>
  <p>Know where your money goes</p>
</div>
""", unsafe_allow_html=True)

st.write("Enter your monthly details. This app doesn't save them.")

with st.form("details"):
    name = st.text_input("Your name")
    income = st.number_input("Monthly income (₹)", min_value=0, step=500)
    cats = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Education"]
    left, right = st.columns(2)
    spend = {}
    for i, c in enumerate(cats):
        col = left if i % 2 == 0 else right
        spend[c] = col.number_input(f"{c} (₹)", min_value=0, step=100)
    submitted = st.form_submit_button("Analyze", type="primary")

if submitted:
    total = sum(spend.values())
    if not name or income == 0 or total == 0:
        st.warning("Please enter your name, income and at least one expense.")
    else:
        savings = income - total
        st.header(f"{name}'s report")
        a, b, c = st.columns(3)
        a.metric("Total spend", f"₹{total:,}")
        b.metric("Left over", f"₹{savings:,}")
        c.metric("Savings rate", f"{savings / income:.0%}")
        st.bar_chart(pd.Series(spend, name="Amount"), color="#22d3ee")
        top = max(spend, key=spend.get)
        st.info(f"Your biggest expense is {top}: {spend[top] / total:.0%} of spending.")
        if savings < 0:
            st.error("You're spending more than you earn.")

st.markdown("""
<div class="footer">
  Made by Hari Rama Krishna Vikkurthi ·
  <a href="https://my-portfolio-yqye.vercel.app" target="_blank">Portfolio</a>
</div>
""", unsafe_allow_html=True)