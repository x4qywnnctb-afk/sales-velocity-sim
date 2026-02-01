# 📊 LXD Impact Analytics Tool

**A functional prototype demonstrating how Learning Experience Design metrics correlate with Business KPIs**

---

## 🎯 Overview

This tool demonstrates the business impact of Learning Experience Design (LXD) by correlating learning metrics (Confidence & Hesitation) with sales performance (Revenue & Time-to-Deal).

**Key Features:**
- ✅ Synthetic data generation for 100 employees (50 Control, 50 Experimental)
- ✅ Interactive Streamlit dashboard with visualizations
- ✅ Real-time KPI calculations and ROI analysis
- ✅ Correlation analysis between learning metrics and business outcomes

---

## 📁 Project Structure

```
LXD_Sales_Impact_Tool/
├── requirements.txt          # Python dependencies
├── generate_data.py          # Data generation script
├── app.py                    # Streamlit dashboard application
├── lrs_data.csv             # Learning Record Store data (generated)
├── crm_data.csv             # CRM/Business data (generated)
└── README.md                # This file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Install Dependencies

Open your terminal/command prompt and navigate to this folder:

```bash
cd LXD_Sales_Impact_Tool
```

Install the required packages:

```bash
pip install -r requirements.txt
```

**Note:** If you encounter permission errors, try:
```bash
pip install --user -r requirements.txt
```

Or on some systems:
```bash
pip3 install -r requirements.txt
```

### Step 2: Generate Data (Already Done!)

The synthetic data has already been generated, but if you want to regenerate it:

```bash
python generate_data.py
```

This creates:
- `lrs_data.csv` - Learning metrics for 100 employees
- `crm_data.csv` - Business performance metrics

### Step 3: Launch the Dashboard

Run the Streamlit application:

```bash
streamlit run app.py
```

The dashboard will automatically open in your default web browser at `http://localhost:8501`

---

## 📊 Generated Data Summary

### Control Group (Traditional L&D):
- **Avg Confidence Score:** 3.02 / 5
- **Avg Hesitation Time:** 20.35 seconds
- **Avg Days to First Deal:** 38.8 days
- **Avg First Month Revenue:** $5,014

### Experimental Group (LXD-Enhanced):
- **Avg Confidence Score:** 4.52 / 5
- **Avg Hesitation Time:** 8.89 seconds
- **Avg Days to First Deal:** 22.0 days
- **Avg First Month Revenue:** $8,533

### Key Results:
- **Revenue Uplift:** ~70% increase
- **Days Saved:** ~16.8 days faster to first deal
- **Confidence Increase:** +49.7%
- **Hesitation Reduction:** -56.3%

---

## 🎨 Dashboard Features

### 1. KPI Row
Four key metrics showing:
- Revenue uplift percentage
- Days saved to first deal
- Confidence score improvement
- Hesitation time reduction

### 2. Chart 1: Confidence Drives Revenue
Scatter plot with trendlines showing the correlation between learner confidence and sales revenue. Color-coded by training group.

### 3. Chart 2: Hesitation Time Comparison
Box plot comparing decision-making speed between control and experimental groups.

### 4. ROI Analysis Section
Comprehensive business insights including:
- Executive summary
- Revenue impact calculations
- Sales velocity improvements
- Learning metrics analysis
- Projected annual impact

### 5. Data Explorer
Expandable section to:
- View raw data
- Download complete dataset as CSV

---

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'streamlit'"
**Solution:** Install dependencies using `pip install -r requirements.txt`

### Issue: "FileNotFoundError" when running app.py
**Solution:** Make sure you're in the correct directory and run `python generate_data.py` first

### Issue: Dashboard won't open
**Solution:** Manually navigate to `http://localhost:8501` in your browser

### Issue: Port already in use
**Solution:** Stop other Streamlit instances or specify a different port:
```bash
streamlit run app.py --server.port 8502
```

---

## 📈 Understanding the Data

### Learning Metrics (lrs_data.csv)

| Column | Description | Control Group | Experimental Group |
|--------|-------------|---------------|-------------------|
| Employee_ID | Unique identifier | EMP001-EMP050 | EMP051-EMP100 |
| Group | Training cohort | Control_Group | Experimental_Group |
| Knowledge_Score | Test score (0-100) | Random 60-95 | Random 60-95 |
| Confidence_Score | Self-reported (1-5) | Mostly 2-4 | Mostly 4-5 |
| Hesitation_Time | Decision speed (seconds) | 10-30s (slow) | 5-12s (fast) |

### Business Metrics (crm_data.csv)

| Column | Description | Control Avg | Experimental Avg |
|--------|-------------|------------|------------------|
| Employee_ID | Unique identifier | Matches LRS | Matches LRS |
| Days_to_First_Deal | Time to first sale | ~45 days | ~20 days |
| First_Month_Revenue | Initial sales | ~$5,000 | ~$8,000 |

**Key Correlation:**
- High Confidence Score → Low Days to Deal → High Revenue
- Low Hesitation Time → Faster Sales Velocity

---

## 🎓 Use Cases

This tool is perfect for:

1. **L&D Professionals:** Demonstrate training ROI to stakeholders
2. **Learning Architects:** Show the value of experience-based design
3. **Sales Leaders:** Understand training impact on team performance
4. **Data Analysts:** Explore correlations between learning and business metrics
5. **Executives:** Make data-driven decisions about training investments

---

## 🛠️ Customization

### Modify Data Parameters

Edit `generate_data.py` to change:
- Number of employees (default: 100)
- Confidence score ranges
- Hesitation time ranges
- Revenue calculations
- Time-to-deal formulas

### Customize Dashboard

Edit `app.py` to:
- Change color schemes
- Add new visualizations
- Modify KPI calculations
- Update insights text
- Add additional charts

---

## 📝 Technical Details

### Data Generation Logic

**Confidence Scores:**
- Control: Random distribution between 2-4 (probability: 30%, 40%, 30%)
- Experimental: Random distribution between 4-5 (probability: 40%, 60%)

**Hesitation Time:**
- Control: Uniform distribution 10-30 seconds
- Experimental: Uniform distribution 5-12 seconds

**Days to First Deal:**
- Formula: Base calculation inversely correlated with confidence + random noise
- Control average targets: ~45 days
- Experimental average targets: ~20 days

**First Month Revenue:**
- Formula: Base calculation positively correlated with confidence + random noise
- Control average targets: ~$5,000
- Experimental average targets: ~$8,000

---

## 🤝 Support & Feedback

This is a prototype tool built for demonstration purposes. The data is synthetically generated to show realistic correlations between learning metrics and business outcomes.

For questions or suggestions:
1. Review the code comments in `generate_data.py` and `app.py`
2. Modify the scripts to fit your specific use case
3. Experiment with different correlation parameters

---

## 📜 License

This is a prototype tool for educational and demonstration purposes.

---

**Built with:** Python 🐍 | Streamlit 🎈 | Plotly 📊 | Pandas 🐼

**Version:** 1.0.0
**Last Updated:** February 2026
