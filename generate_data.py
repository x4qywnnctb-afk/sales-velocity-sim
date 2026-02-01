"""
LXD Impact Analytics Tool - Data Generation Script
Generates synthetic learning (LRS) and business (CRM) data with realistic correlations
"""

import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Configuration
NUM_EMPLOYEES = 100
NUM_PER_GROUP = 50

def generate_lrs_data():
    """Generate Learning Record Store (LRS) data with group-specific characteristics"""

    employee_ids = [f"EMP{str(i+1).zfill(3)}" for i in range(NUM_EMPLOYEES)]

    # Assign groups (first 50 = Control, next 50 = Experimental)
    groups = ["Control_Group"] * NUM_PER_GROUP + ["Experimental_Group"] * NUM_PER_GROUP

    # Knowledge scores (random for both groups, 0-100)
    knowledge_scores = np.random.randint(60, 95, size=NUM_EMPLOYEES)

    # Confidence scores (1-5 scale)
    # Control: mostly 2-4, Experimental: mostly 4-5
    confidence_control = np.random.choice([2, 3, 4], size=NUM_PER_GROUP, p=[0.3, 0.4, 0.3])
    confidence_experimental = np.random.choice([4, 5], size=NUM_PER_GROUP, p=[0.4, 0.6])
    confidence_scores = np.concatenate([confidence_control, confidence_experimental])

    # Hesitation time (seconds)
    # Control: slow 10-30s, Experimental: fast 5-12s
    hesitation_control = np.random.uniform(10, 30, size=NUM_PER_GROUP)
    hesitation_experimental = np.random.uniform(5, 12, size=NUM_PER_GROUP)
    hesitation_times = np.concatenate([hesitation_control, hesitation_experimental])

    # Create DataFrame
    lrs_df = pd.DataFrame({
        'Employee_ID': employee_ids,
        'Group': groups,
        'Knowledge_Score': knowledge_scores,
        'Confidence_Score': confidence_scores,
        'Hesitation_Time': hesitation_times.round(2)
    })

    return lrs_df

def generate_crm_data(lrs_df):
    """Generate CRM data correlated with confidence scores"""

    crm_data = []

    for _, row in lrs_df.iterrows():
        employee_id = row['Employee_ID']
        confidence = row['Confidence_Score']
        group = row['Group']

        # Days to First Deal - negatively correlated with confidence
        # High confidence = fewer days
        # Control avg ~45 days, Experimental avg ~20 days
        if group == "Control_Group":
            # For control: confidence 2-4 maps to ~55-35 days
            base_days = 70 - (confidence * 10)
            days_to_deal = int(base_days + np.random.randint(-10, 10))
        else:
            # For experimental: confidence 4-5 maps to ~25-15 days
            base_days = 45 - (confidence * 5)
            days_to_deal = int(base_days + np.random.randint(-5, 5))

        # First Month Revenue - positively correlated with confidence
        # High confidence = higher revenue
        # Control avg ~$5k, Experimental avg ~$8k
        if group == "Control_Group":
            # For control: confidence 2-4 maps to ~$4k-$6k
            base_revenue = 2000 + (confidence * 1000)
            revenue = int(base_revenue + np.random.randint(-500, 500))
        else:
            # For experimental: confidence 4-5 maps to ~$7k-$9k
            base_revenue = 4000 + (confidence * 1000)
            revenue = int(base_revenue + np.random.randint(-500, 500))

        crm_data.append({
            'Employee_ID': employee_id,
            'Days_to_First_Deal': max(days_to_deal, 5),  # Ensure positive values
            'First_Month_Revenue': max(revenue, 1000)   # Ensure positive values
        })

    crm_df = pd.DataFrame(crm_data)
    return crm_df

def main():
    """Main execution function"""

    print("🚀 Generating LXD Impact Analytics Data...\n")

    # Generate LRS data
    print("📊 Generating Learning Record Store (LRS) data...")
    lrs_df = generate_lrs_data()
    lrs_df.to_csv('lrs_data.csv', index=False)
    print(f"✅ Created lrs_data.csv ({len(lrs_df)} records)")

    # Generate CRM data
    print("\n💼 Generating CRM (Business) data...")
    crm_df = generate_crm_data(lrs_df)
    crm_df.to_csv('crm_data.csv', index=False)
    print(f"✅ Created crm_data.csv ({len(crm_df)} records)")

    # Display summary statistics
    print("\n" + "="*60)
    print("📈 DATA GENERATION SUMMARY")
    print("="*60)

    # Merge for analysis
    merged = lrs_df.merge(crm_df, on='Employee_ID')

    print("\n🔵 CONTROL GROUP (Traditional L&D):")
    control = merged[merged['Group'] == 'Control_Group']
    print(f"   Avg Confidence Score: {control['Confidence_Score'].mean():.2f}")
    print(f"   Avg Hesitation Time: {control['Hesitation_Time'].mean():.2f}s")
    print(f"   Avg Days to First Deal: {control['Days_to_First_Deal'].mean():.1f} days")
    print(f"   Avg First Month Revenue: ${control['First_Month_Revenue'].mean():,.0f}")

    print("\n🟢 EXPERIMENTAL GROUP (LXD-Enhanced):")
    experimental = merged[merged['Group'] == 'Experimental_Group']
    print(f"   Avg Confidence Score: {experimental['Confidence_Score'].mean():.2f}")
    print(f"   Avg Hesitation Time: {experimental['Hesitation_Time'].mean():.2f}s")
    print(f"   Avg Days to First Deal: {experimental['Days_to_First_Deal'].mean():.1f} days")
    print(f"   Avg First Month Revenue: ${experimental['First_Month_Revenue'].mean():,.0f}")

    print("\n" + "="*60)
    print("✨ Data generation complete! Files saved to current directory.")
    print("="*60)

if __name__ == "__main__":
    main()
