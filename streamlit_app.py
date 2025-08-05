import streamlit as st
import pandas as pd

st.title("Seismic Safety App (IS1893)")

# Load dataset
data = pd.read_excel("IS1893_Seismic_Dataset.xlsx")

# User input widgets
building_type = st.selectbox('Building Type', sorted(data['Building Type'].unique()))
floors = st.number_input('No. of Floors', min_value=1, max_value=30)
# Add additional widgets for each input parameter you care about
# Example: st.selectbox('Seismic Zone', sorted(data['Seismic Zone'].unique()))
# Feel free to add more based on your needs

if st.button("Get Results"):
    filtered = data[(data['Building Type'] == building_type) & (data['No. of Floors'] == floors)]
    if not filtered.empty:
        r = filtered.iloc[0]
        st.write('**Base Shear:**', r['Base Shear (kN)'])
        st.write('**Roof Displacement:**', r['Roof Displacement (mm)'])
        st.write('**Risk of Failure (%):**', r['Risk of Failure (%)'])
        st.write('**IS 1893 Compliance:**', '✅ Pass' if r['IS 1893 Compliance']=='Pass' else '❌ Fail')
        st.write('**Safety Margin:**', r['Safety Margin'])
        st.write('**Damage Prediction:**', r['Damage Prediction'])
        st.write('**Recommendation:**', r['Recommendation'])
        # Add lines to display more fields as needed
    else:
        st.warning("No matching record, try other values.")

