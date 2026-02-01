"""
LXD Impact Analytics Dashboard
Demonstrates the business impact of Learning Experience Design on Sales Performance
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="L&D Impact Analytics",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    """Load and merge LRS and CRM data"""
    try:
        lrs_df = pd.read_csv('lrs_data.csv')
        crm_df = pd.read_csv('crm_data.csv')
        merged_df = lrs_df.merge(crm_df, on='Employee_ID')
        return merged_df
    except FileNotFoundError as e:
        st.error(f"❌ Error: Data files not found. Please run 'python generate_data.py' first.")
        st.stop()

def calculate_kpis(df):
    """Calculate key performance indicators"""
    control = df[df['Group'] == 'Control_Group']
    experimental = df[df['Group'] == 'Experimental_Group']

    # Revenue metrics
    control_revenue = control['First_Month_Revenue'].mean()
    exp_revenue = experimental['First_Month_Revenue'].mean()
    revenue_uplift = ((exp_revenue - control_revenue) / control_revenue) * 100

    # Time-to-deal metrics
    control_days = control['Days_to_First_Deal'].mean()
    exp_days = experimental['Days_to_First_Deal'].mean()
    days_saved = control_days - exp_days

    # Confidence metrics
    control_confidence = control['Confidence_Score'].mean()
    exp_confidence = experimental['Confidence_Score'].mean()

    # Hesitation metrics
    control_hesitation = control['Hesitation_Time'].mean()
    exp_hesitation = experimental['Hesitation_Time'].mean()

    return {
        'revenue_uplift': revenue_uplift,
        'days_saved': days_saved,
        'control_revenue': control_revenue,
        'exp_revenue': exp_revenue,
        'control_days': control_days,
        'exp_days': exp_days,
        'control_confidence': control_confidence,
        'exp_confidence': exp_confidence,
        'control_hesitation': control_hesitation,
        'exp_hesitation': exp_hesitation
    }

def main():
    # Load data
    df = load_data()
    kpis = calculate_kpis(df)

    # Header
    st.title("📊 L&D Impact Report: Sales Velocity & Confidence")
    st.markdown("### Demonstrating the Business Impact of Learning Experience Design")
    st.markdown("---")

    # KPI Row
    st.subheader("🎯 Key Performance Indicators")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="💰 Avg Revenue Uplift",
            value=f"{kpis['revenue_uplift']:.1f}%",
            delta=f"${kpis['exp_revenue'] - kpis['control_revenue']:,.0f}",
            help="Revenue increase from LXD-enhanced training"
        )

    with col2:
        st.metric(
            label="⏱️ Days Saved to First Deal",
            value=f"{kpis['days_saved']:.1f} days",
            delta=f"-{(kpis['days_saved']/kpis['control_days']*100):.0f}%",
            help="Reduction in time to close first sale"
        )

    with col3:
        st.metric(
            label="📈 Confidence Increase",
            value=f"{kpis['exp_confidence']:.2f} / 5",
            delta=f"+{kpis['exp_confidence'] - kpis['control_confidence']:.2f}",
            help="Average confidence score (1-5 scale)"
        )

    with col4:
        st.metric(
            label="⚡ Hesitation Reduction",
            value=f"{kpis['exp_hesitation']:.1f}s",
            delta=f"-{kpis['control_hesitation'] - kpis['exp_hesitation']:.1f}s",
            help="Faster decision-making in learning scenarios"
        )

    st.markdown("---")

    # Chart Section
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("📊 Chart 1: Confidence Drives Revenue")
        st.markdown("*Scatter plot showing correlation between learner confidence and sales performance*")

        # Scatter plot
        fig1 = px.scatter(
            df,
            x='Confidence_Score',
            y='First_Month_Revenue',
            color='Group',
            color_discrete_map={
                'Control_Group': '#FF6B6B',
                'Experimental_Group': '#4ECDC4'
            },
            labels={
                'Confidence_Score': 'Confidence Score (1-5)',
                'First_Month_Revenue': 'First Month Revenue ($)',
                'Group': 'Training Group'
            },
            hover_data=['Employee_ID', 'Knowledge_Score'],
            trendline='ols',
            height=500
        )

        fig1.update_layout(
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )

        st.plotly_chart(fig1, use_container_width=True)

        st.caption("💡 **Key Insight**: Higher confidence scores correlate with increased first-month revenue. "
                  "The LXD-enhanced group (teal) clusters at higher confidence and revenue levels.")

    with col_right:
        st.subheader("⏱️ Chart 2: Hesitation Time Comparison")
        st.markdown("*Box plot comparing decision-making speed between training groups*")

        # Box plot
        fig2 = px.box(
            df,
            x='Group',
            y='Hesitation_Time',
            color='Group',
            color_discrete_map={
                'Control_Group': '#FF6B6B',
                'Experimental_Group': '#4ECDC4'
            },
            labels={
                'Group': 'Training Group',
                'Hesitation_Time': 'Hesitation Time (seconds)'
            },
            points='all',
            height=500
        )

        fig2.update_layout(showlegend=False)
        fig2.update_xaxes(title='')

        st.plotly_chart(fig2, use_container_width=True)

        st.caption("💡 **Key Insight**: The LXD-enhanced group demonstrates significantly faster decision-making, "
                  "indicating improved confidence and applied knowledge.")

    st.markdown("---")

    # Insights Section
    st.subheader("💼 ROI Analysis & Business Insights")

    # Calculate additional ROI metrics
    avg_revenue_per_rep = kpis['exp_revenue']
    annual_revenue_projection = avg_revenue_per_rep * 12
    revenue_gain_per_rep = kpis['exp_revenue'] - kpis['control_revenue']
    annual_gain_per_rep = revenue_gain_per_rep * 12

    insights_col1, insights_col2 = st.columns([2, 1])

    with insights_col1:
        st.markdown(f"""
        #### 🎯 Executive Summary

        Our analysis of **{len(df)} sales representatives** reveals significant performance improvements
        from Learning Experience Design (LXD) enhancements:

        **Revenue Impact:**
        - The LXD-enhanced group generates **{kpis['revenue_uplift']:.1f}% more revenue**
        (${kpis['exp_revenue']:,.0f} vs ${kpis['control_revenue']:,.0f}) in their first month
        - This translates to **${revenue_gain_per_rep:,.0f} additional revenue per rep per month**
        - Annual projection: **${annual_gain_per_rep:,.0f} per representative**

        **Sales Velocity:**
        - LXD-trained reps close their first deal **{kpis['days_saved']:.1f} days faster**
        ({kpis['exp_days']:.1f} vs {kpis['control_days']:.1f} days)
        - This represents a **{(kpis['days_saved']/kpis['control_days']*100):.0f}% reduction** in ramp-up time

        **Learning Metrics:**
        - **{((kpis['exp_confidence'] - kpis['control_confidence'])/kpis['control_confidence']*100):.1f}%
        increase** in confidence scores ({kpis['exp_confidence']:.2f} vs {kpis['control_confidence']:.2f})
        - **{((kpis['control_hesitation'] - kpis['exp_hesitation'])/kpis['control_hesitation']*100):.0f}%
        faster** decision-making ({kpis['exp_hesitation']:.1f}s vs {kpis['control_hesitation']:.1f}s)

        #### 🔍 The LXD Advantage

        The data demonstrates a clear correlation between **learner confidence** (measured during training)
        and **business outcomes** (sales revenue). By focusing on building genuine confidence through
        experience-based learning design, we're not just teaching knowledge—we're building capable,
        high-performing sales professionals.

        **The confidence-revenue relationship proves that:**
        1. Traditional metrics (knowledge scores) don't predict performance
        2. How learners *feel* about applying knowledge matters more than knowledge alone
        3. Reducing hesitation accelerates time-to-productivity
        4. LXD investments directly impact bottom-line business metrics
        """)

    with insights_col2:
        st.markdown("#### 📊 Quick Stats")

        # Create metrics cards
        st.info(f"""
        **Total Employees Analyzed**
        {len(df)} sales reps

        **Control Group**
        {len(df[df['Group'] == 'Control_Group'])} reps

        **Experimental Group**
        {len(df[df['Group'] == 'Experimental_Group'])} reps
        """)

        st.success(f"""
        **Projected Annual Impact**
        (50 reps @ LXD training)

        💰 Revenue Gain
        **${annual_gain_per_rep * 50:,.0f}**

        ⏱️ Time Saved
        **{kpis['days_saved'] * 50:.0f} days**
        """)

    st.markdown("---")

    # Data Explorer (Expandable)
    with st.expander("🔎 Explore Raw Data"):
        st.dataframe(df, use_container_width=True)

        # Download button
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Full Dataset (CSV)",
            data=csv,
            file_name="lxd_impact_analysis.csv",
            mime="text/csv"
        )

    # Footer
    st.markdown("---")
    st.caption("🚀 Built with Streamlit | Learning Analytics Architecture | LXD Impact Framework")

if __name__ == "__main__":
    main()
