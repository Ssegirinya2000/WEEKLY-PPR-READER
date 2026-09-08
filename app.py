import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO
import base64

# Page settings
st.set_page_config(
    page_title="ART Weekly Dashboard - Kalangala HC IV",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    /* Header styling */
    .header {
        background-color: #1a5f3a;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
    }
    .header h1 {
        color: white;
        margin: 0;
        font-size: 2.5rem;
        font-weight: 600;
    }
    .header-subtitle {
        color: #e8f5e9;
        font-size: 1.1rem;
        margin-top: 0.5rem;
    }
    
    /* KPI Card styling */
    .kpi-card {
        background-color: white;
        padding: 1.2rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 5px solid #1a5f3a;
        margin-bottom: 1rem;
        transition: transform 0.2s;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.15);
    }
    .kpi-number {
        font-size: 2rem;
        font-weight: 700;
        color: #1a5f3a;
        margin: 0.5rem 0;
    }
    .kpi-label {
        font-size: 0.9rem;
        color: #666;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Sidebar styling */
    .sidebar-content {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
    }
    .sidebar-header {
        color: #1a5f3a;
        font-weight: 700;
        font-size: 1.2rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #1a5f3a;
        margin-bottom: 1rem;
    }
    
    /* Table styling - IMPROVED VISIBILITY */
    .styled-table {
        border-collapse: collapse;
        width: 100%;
        font-size: 0.95rem;
        background-color: white;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .styled-table thead tr {
        background-color: #1a5f3a;
        color: #ffffff !important;
        text-align: center;
        font-weight: 700;
        font-size: 1rem;
    }
    .styled-table thead th {
        color: #ffffff !important;
        padding: 12px 15px;
        font-weight: 700;
    }
    .styled-table tbody tr {
        border-bottom: 1px solid #e0e0e0;
        transition: background-color 0.3s;
    }
    .styled-table tbody tr:nth-of-type(even) {
        background-color: #f0f7f0;
    }
    .styled-table tbody tr:nth-of-type(odd) {
        background-color: #ffffff;
    }
    .styled-table tbody tr:hover {
        background-color: #d4e8d4 !important;
        cursor: pointer;
    }
    .styled-table tbody td {
        text-align: center;
        padding: 10px 15px;
        color: #1a1a1a !important;
        font-weight: 500;
    }
    .styled-table .total-row {
        font-weight: 800;
        background-color: #c8e0c8 !important;
        border-top: 3px solid #1a5f3a;
    }
    .styled-table .total-row td {
        color: #0d3b1f !important;
        font-weight: 800;
    }
    .styled-table .nlic-row {
        font-weight: 700;
        background-color: #fff3e0 !important;
    }
    .styled-table .nlic-row td {
        color: #bf360c !important;
        font-weight: 700;
    }
    .styled-table .nlic-total-row {
        font-weight: 800;
        background-color: #ffccbc !important;
        border-top: 3px solid #bf360c;
    }
    .styled-table .nlic-total-row td {
        color: #bf360c !important;
        font-weight: 800;
    }
    .styled-table .separator-row {
        background-color: #e0e0e0 !important;
        height: 5px;
    }
    .styled-table .separator-row td {
        padding: 2px !important;
        background-color: #e0e0e0 !important;
    }
    .styled-table tbody td:first-child {
        font-weight: 600;
        color: #1a5f3a !important;
        text-align: left;
        padding-left: 20px;
    }
    .styled-table .nlic-row td:first-child {
        color: #bf360c !important;
    }
    .styled-table tbody tr:last-child {
        border-bottom: 2px solid #1a5f3a;
    }
    
    /* NLIC specific styling */
    .nlic-card {
        background-color: #fff3e0;
        border-left: 5px solid #bf360c !important;
    }
    .nlic-number {
        color: #bf360c !important;
    }
    
    /* Footer styling */
    .footer {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin-top: 2rem;
        text-align: center;
        color: #666;
        font-size: 0.9rem;
        border-top: 3px solid #1a5f3a;
    }
    
    /* Status badges */
    .badge-success {
        background-color: #4caf50;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
    }
    .badge-warning {
        background-color: #ff9800;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
    }
    .badge-danger {
        background-color: #f44336;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
    }
    .badge-nlic {
        background-color: #bf360c;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
    }
    
    /* Divider */
    .custom-divider {
        border: 0;
        height: 2px;
        background: linear-gradient(to right, #1a5f3a, #4caf50, transparent);
        margin: 2rem 0;
    }
    .nlic-divider {
        border: 0;
        height: 2px;
        background: linear-gradient(to right, #bf360c, #ff6d00, transparent);
        margin: 2rem 0;
    }
    
    /* Download button styling */
    .download-btn {
        background-color: #1a5f3a;
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 5px;
        border: none;
        font-weight: 600;
        transition: background-color 0.2s;
    }
    .download-btn:hover {
        background-color: #0d4528;
    }
    
    /* Info box styling */
    .info-box {
        background-color: #e8f5e9;
        border-left: 4px solid #1a5f3a;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .nlic-info-box {
        background-color: #fff3e0;
        border-left: 4px solid #bf360c;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    /* ========================= */
    /* IMPROVED TAB STYLING */
    /* ========================= */
    
    /* Main tabs container */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background-color: #f0f2f6;
        padding: 6px;
        border-radius: 12px;
        margin-bottom: 1rem;
        border: 1px solid #d0d0d0;
    }
    
    /* Individual tab buttons - default state */
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 10px 24px;
        font-weight: 700;
        font-size: 1rem;
        background-color: transparent;
        color: #1a1a1a !important;
        transition: all 0.3s ease;
        border: 2px solid transparent;
        letter-spacing: 0.3px;
    }
    
    /* Tab text - default state (BOLD DARK) */
    .stTabs [data-baseweb="tab"] p {
        color: #1a1a1a !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
    }
    
    /* Tab icons - default state */
    .stTabs [data-baseweb="tab"] svg {
        fill: #1a1a1a !important;
        opacity: 0.8;
    }
    
    /* Hover state for tabs */
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #e8f5e9 !important;
        border-color: #4caf50 !important;
        transform: translateY(-1px);
        box-shadow: 0 2px 8px rgba(26, 95, 58, 0.15);
    }
    
    .stTabs [data-baseweb="tab"]:hover p {
        color: #1a5f3a !important;
    }
    
    .stTabs [data-baseweb="tab"]:hover svg {
        fill: #1a5f3a !important;
        opacity: 1;
    }
    
    /* Active/Selected tab */
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background-color: #1a5f3a !important;
        border-color: #1a5f3a !important;
        box-shadow: 0 4px 12px rgba(26, 95, 58, 0.3);
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] p {
        color: #ffffff !important;
        font-weight: 700 !important;
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] svg {
        fill: #ffffff !important;
        opacity: 1;
    }
    
    /* Focus state (accessibility) */
    .stTabs [data-baseweb="tab"]:focus {
        outline: 2px solid #1a5f3a;
        outline-offset: 2px;
    }
    
    /* ========================= */
    /* SUB-TABS STYLING */
    /* ========================= */
    
    /* Sub-tabs container */
    .stTabs [data-baseweb="tab-list"] [data-baseweb="tab-list"] {
        background-color: #fafafa;
        border: 1px solid #e0e0e0;
    }
    
    /* Sub-tab default state */
    .stTabs [data-baseweb="tab-list"] [data-baseweb="tab"] {
        padding: 8px 18px;
        font-weight: 600;
        font-size: 0.95rem;
        background-color: transparent;
        color: #1a1a1a !important;
    }
    
    .stTabs [data-baseweb="tab-list"] [data-baseweb="tab"] p {
        color: #1a1a1a !important;
        font-weight: 600 !important;
    }
    
    /* Sub-tab hover state */
    .stTabs [data-baseweb="tab-list"] [data-baseweb="tab"]:hover {
        background-color: #fff3e0 !important;
        border-color: #bf360c !important;
    }
    
    .stTabs [data-baseweb="tab-list"] [data-baseweb="tab"]:hover p {
        color: #bf360c !important;
    }
    
    /* Sub-tab active state */
    .stTabs [data-baseweb="tab-list"] [data-baseweb="tab"][aria-selected="true"] {
        background-color: #bf360c !important;
        border-color: #bf360c !important;
    }
    
    .stTabs [data-baseweb="tab-list"] [data-baseweb="tab"][aria-selected="true"] p {
        color: #ffffff !important;
        font-weight: 700 !important;
    }
    
    /* Patient list container */
    .patient-list-container {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #1a5f3a;
        margin: 1rem 0;
    }
    .patient-list-container-nlic {
        background-color: #fff3e0;
        border-left: 4px solid #bf360c;
    }
    
    /* Button styling for download buttons */
    .stButton button {
        font-weight: 700 !important;
        background-color: #1a5f3a !important;
        color: white !important;
        border: none !important;
        padding: 0.5rem 1.5rem !important;
        border-radius: 8px !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton button:hover {
        background-color: #0d4528 !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(26, 95, 58, 0.3);
    }
    
    .stButton button:active {
        transform: translateY(0px);
    }
</style>
""", unsafe_allow_html=True)

# =========================
# Helper Functions
# =========================

def get_week_dates(sunday_date):
    """Calculate week start (Sunday) and end (Saturday)"""
    start = pd.to_datetime(sunday_date)
    end = start + timedelta(days=6)
    return start, end

def indicator_summary(data):
    """Calculate summary statistics for each demographic group"""
    result = []
    groups = [
        ("Ped Male", "Ped", "M"),
        ("Adult Male", "Adult", "M"),
        ("Ped Female", "Ped", "F"),
        ("Adult Female", "Adult", "F")
    ]
    
    for name, age, gender in groups:
        result.append(
            len(
                data[
                    (data["Age_Group"] == age) &
                    (data["GD"] == gender)
                ]
            )
        )
    
    return result + [len(data)]

def create_kpi_card(label, value, color="#1a5f3a", is_nlic=False):
    """Create a styled KPI card"""
    card_class = "nlic-card" if is_nlic else "kpi-card"
    number_class = "nlic-number" if is_nlic else "kpi-number"
    return f"""
    <div class="{card_class}" style="border-left-color: {color};">
        <div class="kpi-label">{label}</div>
        <div class="{number_class}">{value:,}</div>
    </div>
    """

def create_styled_table(df):
    """Convert DataFrame to styled HTML table with improved visibility"""
    html = """
    <table class="styled-table">
        <thead>
            <tr>
    """
    # Add headers
    for col in df.columns:
        html += f"<th>{col}</th>"
    html += "</tr></thead><tbody>"
    
    # Add rows
    for idx, row in df.iterrows():
        # Check if this is a separator or NLIC row
        if row.iloc[0] == '---':
            html += '<tr class="separator-row"><td colspan="100%" style="background-color: #e0e0e0; padding: 2px;"></td></tr>'
        elif row.iloc[0] in ['Transfer Out', 'Deceased', 'Lost to Follow Up']:
            html += '<tr class="nlic-row">'
            for val in row:
                html += f"<td>{val}</td>"
            html += "</tr>"
        elif row.iloc[0] == 'Total NLIC':
            html += '<tr class="nlic-total-row">'
            for val in row:
                html += f"<td>{val}</td>"
            html += "</tr>"
        elif row.iloc[0] == 'Total Initiated':
            html += '<tr class="total-row">'
            for val in row:
                html += f"<td>{val}</td>"
            html += "</tr>"
        else:
            html += "<tr>"
            for val in row:
                html += f"<td>{val}</td>"
            html += "</tr>"
    
    html += "</tbody></table>"
    return html

def create_charts(data, start_date, end_date, nlic_data=None):
    """Generate professional charts"""
    # Prepare data for charts (excluding NLIC for main charts)
    chart_data = []
    for idx, row in data.iterrows():
        if row['Data'] not in ['Total Initiated', '---', 'Transfer Out', 'Deceased', 'Lost to Follow Up', 'Total NLIC']:
            chart_data.append({
                'Indicator': row['Data'],
                'Ped Male': row['Ped Male'],
                'Adult Male': row['Adult Male'],
                'Ped Female': row['Ped Female'],
                'Adult Female': row['Adult Female'],
                'Total': row['Total']
            })
    
    chart_df = pd.DataFrame(chart_data)
    
    # 1. Gender Distribution (Total by Gender)
    gender_data = {
        'Male': chart_df['Ped Male'].sum() + chart_df['Adult Male'].sum(),
        'Female': chart_df['Ped Female'].sum() + chart_df['Adult Female'].sum()
    }
    gender_df = pd.DataFrame(list(gender_data.items()), columns=['Gender', 'Count'])
    
    fig1 = px.pie(gender_df, values='Count', names='Gender', 
                  title='Gender Distribution',
                  color_discrete_sequence=['#1a5f3a', '#4caf50'],
                  hole=0.3)
    fig1.update_traces(textposition='inside', textinfo='percent+label')
    fig1.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#1a1a1a')
    )
    
    # 2. Adults vs Paediatric
    age_data = {
        'Paediatric (<15)': chart_df['Ped Male'].sum() + chart_df['Ped Female'].sum(),
        'Adult (15+)': chart_df['Adult Male'].sum() + chart_df['Adult Female'].sum()
    }
    age_df = pd.DataFrame(list(age_data.items()), columns=['Age Group', 'Count'])
    
    fig2 = px.bar(age_df, x='Age Group', y='Count', 
                  title='Adults vs Paediatric',
                  color='Age Group',
                  color_discrete_sequence=['#1a5f3a', '#4caf50'])
    fig2.update_layout(
        showlegend=False, 
        xaxis_title="", 
        yaxis_title="Number of Clients",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#1a1a1a')
    )
    
    # 3. Weekly Indicators
    fig3 = px.bar(chart_df, x='Indicator', y=['Ped Male', 'Adult Male', 'Ped Female', 'Adult Female'],
                  title=f'Weekly Indicators ({start_date.strftime("%d/%m/%Y")} - {end_date.strftime("%d/%m/%Y")})',
                  barmode='group',
                  color_discrete_sequence=['#1a5f3a', '#2e7d32', '#4caf50', '#81c784'])
    fig3.update_layout(
        xaxis_title="", 
        yaxis_title="Number of Clients",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#1a1a1a'),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    # 4. Missed vs Returned
    missed_returned = chart_df[chart_df['Indicator'].isin(['Missed Appointment', 'Followed Up', 'RTT'])]
    fig4 = px.bar(missed_returned, x='Indicator', y=['Ped Male', 'Adult Male', 'Ped Female', 'Adult Female'],
                  title='Missed vs Returned vs RTT',
                  barmode='group',
                  color_discrete_sequence=['#f44336', '#ff9800', '#ffc107', '#fff176'])
    fig4.update_layout(
        xaxis_title="", 
        yaxis_title="Number of Clients",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#1a1a1a'),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    # 5. Tx New vs Transfer In
    tx_transfer = chart_df[chart_df['Indicator'].isin(['Tx New', 'Transfer IN'])]
    fig5 = px.bar(tx_transfer, x='Indicator', y=['Ped Male', 'Adult Male', 'Ped Female', 'Adult Female'],
                  title='New Initiations vs Transfers',
                  barmode='group',
                  color_discrete_sequence=['#2196f3', '#64b5f6', '#90caf9', '#bbdefb'])
    fig5.update_layout(
        xaxis_title="", 
        yaxis_title="Number of Clients",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#1a1a1a'),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    # 6. Refill Distribution
    refill_data = chart_df[chart_df['Indicator'] == 'Refills']
    if not refill_data.empty:
        refill_values = {
            'Ped Male': refill_data['Ped Male'].values[0],
            'Adult Male': refill_data['Adult Male'].values[0],
            'Ped Female': refill_data['Ped Female'].values[0],
            'Adult Female': refill_data['Adult Female'].values[0]
        }
        refill_df = pd.DataFrame(list(refill_values.items()), columns=['Group', 'Count'])
        fig6 = px.pie(refill_df, values='Count', names='Group',
                      title='Refill Distribution by Demographics',
                      color_discrete_sequence=['#1a5f3a', '#2e7d32', '#4caf50', '#81c784'],
                      hole=0.3)
        fig6.update_traces(textposition='inside', textinfo='percent+label')
        fig6.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#1a1a1a')
        )
        
        # Add NLIC charts if data available
        if nlic_data is not None and not nlic_data.empty:
            # 7. NLIC Distribution
            nlic_chart_data = []
            for idx, row in nlic_data.iterrows():
                if row['Data'] in ['Transfer Out', 'Deceased', 'Lost to Follow Up']:
                    nlic_chart_data.append({
                        'Indicator': row['Data'],
                        'Ped Male': row['Ped Male'],
                        'Adult Male': row['Adult Male'],
                        'Ped Female': row['Ped Female'],
                        'Adult Female': row['Adult Female'],
                        'Total': row['Total']
                    })
            
            if nlic_chart_data:
                nlic_df = pd.DataFrame(nlic_chart_data)
                fig7 = px.bar(nlic_df, x='Indicator', y=['Ped Male', 'Adult Male', 'Ped Female', 'Adult Female'],
                              title=f'NLIC Distribution ({start_date.strftime("%d/%m/%Y")} - {end_date.strftime("%d/%m/%Y")})',
                              barmode='group',
                              color_discrete_sequence=['#bf360c', '#e65100', '#ff6d00', '#ff9100'])
                fig7.update_layout(
                    xaxis_title="", 
                    yaxis_title="Number of Clients",
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#1a1a1a'),
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
                )
                
                # 8. NLIC Pie Chart
                nlic_total = {
                    'Transfer Out': nlic_df['Total'].iloc[0] if len(nlic_df) > 0 else 0,
                    'Deceased': nlic_df['Total'].iloc[1] if len(nlic_df) > 1 else 0,
                    'Lost to Follow Up': nlic_df['Total'].iloc[2] if len(nlic_df) > 2 else 0
                }
                nlic_total_df = pd.DataFrame(list(nlic_total.items()), columns=['Category', 'Count'])
                fig8 = px.pie(nlic_total_df, values='Count', names='Category',
                              title='NLIC Breakdown',
                              color_discrete_sequence=['#bf360c', '#e65100', '#ff6d00'],
                              hole=0.3)
                fig8.update_traces(textposition='inside', textinfo='percent+label')
                fig8.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#1a1a1a')
                )
                
                return [fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8]
    
    return [fig1, fig2, fig3, fig4, fig5, fig6]

def display_patient_list(df, title, columns_to_show=None, is_nlic=False):
    """Display a patient list with download option"""
    if df.empty:
        st.warning(f"No {title} clients found for the selected period.")
        return None
    
    # Select columns to display
    if columns_to_show is None:
        columns_to_show = ['ART', 'GD', 'Age', 'Age_Group']
    
    # Filter to available columns
    available_cols = [col for col in columns_to_show if col in df.columns]
    display_df = df[available_cols].copy()
    
    # Add NLIC specific columns if available
    if is_nlic:
        if 'TO' in df.columns and 'TO' in display_df.columns:
            display_df['Transfer Out Date'] = df['TO'].dt.strftime('%d/%m/%Y')
        if 'DD' in df.columns and 'DD' in display_df.columns:
            display_df['Deceased Date'] = df['DD'].dt.strftime('%d/%m/%Y')
        if 'RD' in df.columns and 'RD' in display_df.columns:
            display_df['RD Date'] = df['RD'].dt.strftime('%d/%m/%Y')
        if 'RD_90' in df.columns and 'RD_90' in display_df.columns:
            display_df['90-Day Mark'] = df['RD_90'].dt.strftime('%d/%m/%Y')
    
    # Display count
    st.markdown(f"**Total {title}: {len(df)} clients**")
    
    # Display table
    st.dataframe(display_df, use_container_width=True)
    
    return display_df

def create_excel_download(lost_followup_df, transfer_out_df, deceased_df, start_date, end_date):
    """Create Excel workbook with multiple sheets"""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        # Sheet 1: Lost to Follow Up
        if not lost_followup_df.empty:
            lost_display = lost_followup_df[['ART', 'GD', 'Age', 'Age_Group', 'RD', 'RD_90']].copy()
            lost_display['RD'] = lost_display['RD'].dt.strftime('%d/%m/%Y')
            lost_display['RD_90'] = lost_display['RD_90'].dt.strftime('%d/%m/%Y')
            lost_display.to_excel(writer, sheet_name='Lost to Follow Up', index=False)
        else:
            pd.DataFrame({'Message': ['No Lost to Follow Up clients found']}).to_excel(
                writer, sheet_name='Lost to Follow Up', index=False
            )
        
        # Sheet 2: Transfer Out
        if not transfer_out_df.empty:
            transfer_display = transfer_out_df[['ART', 'GD', 'Age', 'Age_Group', 'TO']].copy()
            transfer_display['TO'] = transfer_display['TO'].dt.strftime('%d/%m/%Y')
            transfer_display.to_excel(writer, sheet_name='Transfer Out', index=False)
        else:
            pd.DataFrame({'Message': ['No Transfer Out clients found']}).to_excel(
                writer, sheet_name='Transfer Out', index=False
            )
        
        # Sheet 3: Deceased
        if not deceased_df.empty:
            deceased_display = deceased_df[['ART', 'GD', 'Age', 'Age_Group', 'DD']].copy()
            deceased_display['DD'] = deceased_display['DD'].dt.strftime('%d/%m/%Y')
            deceased_display.to_excel(writer, sheet_name='Deceased', index=False)
        else:
            pd.DataFrame({'Message': ['No Deceased clients found']}).to_excel(
                writer, sheet_name='Deceased', index=False
            )
        
        # Sheet 4: Summary
        summary_data = {
            'Indicator': ['Transfer Out', 'Deceased', 'Lost to Follow Up', 'Total NLIC'],
            'Count': [
                len(transfer_out_df),
                len(deceased_df),
                len(lost_followup_df),
                len(transfer_out_df) + len(deceased_df) + len(lost_followup_df)
            ],
            'Reporting Week': [f"{start_date.strftime('%d/%m/%Y')} - {end_date.strftime('%d/%m/%Y')}"] * 4
        }
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # Format the Excel sheets (optional)
        for sheet_name in writer.sheets:
            worksheet = writer.sheets[sheet_name]
            # Auto-adjust column widths
            for column in worksheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[column_letter].width = adjusted_width
    
    return output.getvalue()

# =========================
# Main Application
# =========================

# Header
st.markdown("""
<div class="header">
    <h1>🏥 KALANGALA HEALTH CENTRE IV</h1>
    <div class="header-subtitle">ART Client Monitoring Dashboard • Monitoring • Retention • Reporting • Decision Support</div>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("""
    <div class="sidebar-content">
        <div class="sidebar-header">🏥 KALANGALA HC IV</div>
    </div>
    """, unsafe_allow_html=True)
    
    # File upload
    uploaded_file = st.file_uploader(
        "📤 Upload ART Extract",
        type=["xlsx"],
        help="Upload the ART Excel extract file from the facility"
    )
    
    st.markdown("---")
    
    # Reporting week selection
    st.markdown("### 📅 Reporting Week")
    
    # Get today's date and find the most recent Sunday
    today = datetime.today()
    days_since_sunday = (today.weekday() + 1) % 7
    default_sunday = today - timedelta(days=days_since_sunday)
    
    reporting_sunday = st.date_input(
        "Select Reporting Sunday",
        default_sunday,
        help="Select the Sunday that starts the reporting week"
    )
    
    # Calculate week dates
    start_date, end_date = get_week_dates(reporting_sunday)
    
    # Display week range
    st.info(f"""
    **Week Start (Sunday)**  
    {start_date.strftime('%d/%m/%Y')}
    
    **Week End (Saturday)**  
    {end_date.strftime('%d/%m/%Y')}
    """)
    
    st.markdown("---")
    
    # Dashboard filters
    st.markdown("### 🔍 Dashboard Filters")
    
    st.markdown("---")
    
    # Download options
    st.markdown("### 📥 Download Report")
    download_format = st.radio(
        "Select Format",
        ["CSV", "Excel"],
        horizontal=True
    )
    
    st.markdown("---")
    
    # Version info
    st.markdown("""
    <div style="font-size: 0.8rem; color: #666; text-align: center; margin-top: 1rem;">
        <strong>Developed by</strong><br>
        Steven Ssegirinya<br>
        Data Assistant<br>
        Kalangala Health Centre IV<br>
        <span style="font-size: 0.7rem;">Version 2.0</span>
    </div>
    """, unsafe_allow_html=True)

# Main content
if uploaded_file:
    # Read data
    df = pd.read_excel(uploaded_file)
    
    # Success message
    st.success(f"✅ File uploaded successfully! Found {len(df)} records.")
    
    # Check required columns
    required_columns = ["ART", "GD", "Age", "AS", "RD", "RD1", "LD", "TI"]
    missing = [col for col in required_columns if col not in df.columns]
    
    if missing:
        st.error(f"❌ Missing columns: {', '.join(missing)}")
        st.stop()
    
    # Check for additional columns needed for NLIC
    nlic_columns = ["TO", "DD"]
    missing_nlic = [col for col in nlic_columns if col not in df.columns]
    if missing_nlic:
        st.warning(f"⚠️ Missing NLIC columns: {', '.join(missing_nlic)}. NLIC indicators will be limited.")
        # Create empty columns if missing
        for col in missing_nlic:
            df[col] = pd.NaT
    
    # Data processing
    with st.spinner("Processing data..."):
        # Convert dates
        date_columns = ["AS", "RD", "RD1", "LD", "TI", "TO", "DD"]
        for col in date_columns:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors="coerce")
        
        # Create age groups
        df["Age_Group"] = df["Age"].apply(lambda x: "Ped" if x <= 14 else "Adult")
        
        # Clean gender
        df["GD"] = df["GD"].astype(str).str.upper().str.strip()
    
    # =========================
    # Indicator Calculations
    # =========================
    
    # Appointment
    appointment = df[
        ((df["RD"] >= start_date) & (df["RD"] <= end_date)) |
        ((df["RD1"] >= start_date) & (df["RD1"] <= end_date))
    ]
    
    # Missed Appointment
    missed = df[(df["RD"] >= start_date) & (df["RD"] <= end_date)]
    
    # Follow up
    followup = missed.copy()
    
    # RTT
    df["RTT_Days"] = (df["LD"] - df["RD1"]).dt.days
    rtt = df[
        (df["RTT_Days"] >= 90) &
        (df["LD"] >= start_date) &
        (df["LD"] <= end_date)
    ]
    
    # Tx New
    txnew = df[(df["AS"] >= start_date) & (df["AS"] <= end_date)]
    
    # Transfer IN
    transfer = df[(df["TI"] >= start_date) & (df["TI"] <= end_date)]
    
    # Refills
    refill = df[(df["LD"] >= start_date) & (df["LD"] <= end_date)]
    
    # Total Initiated
    total_initiated = pd.concat([rtt, txnew, transfer]).drop_duplicates(subset=["ART"])
    
    # =========================
    # NLIC Calculations
    # =========================
    
    # 1. Transfer Out
    transfer_out = df[
        (df["TO"] >= start_date) & 
        (df["TO"] <= end_date) &
        (df["TO"].notna())
    ].copy()
    
    # 2. Deceased
    deceased = df[
        (df["DD"] >= start_date) & 
        (df["DD"] <= end_date) &
        (df["DD"].notna())
    ].copy()
    
    # 3. Lost to Follow Up
    # Clients whose RD makes 90 days in the reporting week
    lost_followup = df[
        (df["RD"].notna()) &
        (df["DD"].isna()) &  # Exclude those with DD (deceased)
        (df["TO"].isna() | (df["LD"] > df["TO"]))  # Include those who transferred out but came back
    ].copy()
    
    # Calculate the 90-day mark for each client
    lost_followup["RD_90"] = lost_followup["RD"] + pd.Timedelta(days=90)
    
    # Filter those whose 90-day mark falls in the reporting week
    lost_followup = lost_followup[
        (lost_followup["RD_90"] >= start_date) &
        (lost_followup["RD_90"] <= end_date)
    ]
    
    # Total NLIC
    total_nlic = pd.concat([transfer_out, deceased, lost_followup]).drop_duplicates(subset=["ART"])
    
    # =========================
    # Tabs with Improved Styling
    # =========================
    
    # Create tabs with clear, bold text
    tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "📋 Patient Lists", "📥 Download All"])
    
    # =========================
    # TAB 1: Dashboard
    # =========================
    with tab1:
        # KPI Cards
        st.markdown("### 📊 Key Performance Indicators")
        
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        
        with col1:
            st.markdown(create_kpi_card("Appointments", len(appointment)), unsafe_allow_html=True)
        with col2:
            st.markdown(create_kpi_card("Missed", len(missed), "#f44336"), unsafe_allow_html=True)
        with col3:
            st.markdown(create_kpi_card("RTT", len(rtt), "#ff9800"), unsafe_allow_html=True)
        with col4:
            st.markdown(create_kpi_card("Tx New", len(txnew), "#2196f3"), unsafe_allow_html=True)
        with col5:
            st.markdown(create_kpi_card("Transfer In", len(transfer), "#9c27b0"), unsafe_allow_html=True)
        with col6:
            st.markdown(create_kpi_card("Refills", len(refill), "#4caf50"), unsafe_allow_html=True)
        
        st.markdown("<hr class='custom-divider'>", unsafe_allow_html=True)
        
        # NLIC KPI Cards
        st.markdown("### ⚠️ NLIC (Net Loss In Care) Indicators")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(create_kpi_card("Transfer Out", len(transfer_out), "#bf360c", True), unsafe_allow_html=True)
        with col2:
            st.markdown(create_kpi_card("Deceased", len(deceased), "#e65100", True), unsafe_allow_html=True)
        with col3:
            st.markdown(create_kpi_card("Lost to Follow Up", len(lost_followup), "#ff6d00", True), unsafe_allow_html=True)
        with col4:
            st.markdown(create_kpi_card("Total NLIC", len(total_nlic), "#d32f2f", True), unsafe_allow_html=True)
        
        st.markdown("<hr class='nlic-divider'>", unsafe_allow_html=True)
        
        # Reporting Table
        st.markdown("### 📋 Detailed Report")
        
        # Main report data
        main_data = [
            ["Appointment", *indicator_summary(appointment)],
            ["Missed Appointment", *indicator_summary(missed)],
            ["Followed Up", *indicator_summary(followup)],
            ["RTT", *indicator_summary(rtt)],
            ["Tx New", *indicator_summary(txnew)],
            ["Transfer IN", *indicator_summary(transfer)],
            ["Refills", *indicator_summary(refill)],
            ["Total Initiated", *indicator_summary(total_initiated)]
        ]
        
        # NLIC data
        nlic_data = [
            ["Transfer Out", *indicator_summary(transfer_out)],
            ["Deceased", *indicator_summary(deceased)],
            ["Lost to Follow Up", *indicator_summary(lost_followup)],
            ["Total NLIC", *indicator_summary(total_nlic)]
        ]
        
        # Combine with separator
        combined_data = main_data + [["---", "", "", "", "", ""]] + nlic_data
        
        report = pd.DataFrame(
            combined_data,
            columns=["Data", "Ped Male", "Adult Male", "Ped Female", "Adult Female", "Total"]
        )
        
        # Display styled table
        st.markdown(create_styled_table(report), unsafe_allow_html=True)
        
        st.markdown("<hr class='custom-divider'>", unsafe_allow_html=True)
        
        # Charts
        st.markdown("### 📊 Visual Analytics")
        
        # Create NLIC DataFrame for charts
        nlic_df = pd.DataFrame(
            nlic_data,
            columns=["Data", "Ped Male", "Adult Male", "Ped Female", "Adult Female", "Total"]
        )
        
        # Create and display charts
        charts = create_charts(report, start_date, end_date, nlic_df)
        
        # Display charts in a grid
        chart_cols = st.columns(2)
        
        for i, fig in enumerate(charts):
            with chart_cols[i % 2]:
                st.plotly_chart(fig, use_container_width=True)
    
    # =========================
    # TAB 2: Patient Lists
    # =========================
    with tab2:
        st.markdown("### 📋 NLIC Patient Lists")
        st.markdown("View and export patient-level data for NLIC indicators")
        
        # Sub-tabs for each NLIC category with improved styling
        sub_tab1, sub_tab2, sub_tab3 = st.tabs(["🔴 Lost to Follow Up", "🟠 Transfer Out", "⚫ Deceased"])
        
        with sub_tab1:
            st.markdown("""
            <div class="patient-list-container patient-list-container-nlic">
                <h4>🔴 Lost to Follow Up Clients</h4>
                <p>Clients whose RD (Return Date) makes 90 days in the reporting week.</p>
            </div>
            """, unsafe_allow_html=True)
            
            lost_display = display_patient_list(
                lost_followup, 
                "Lost to Follow Up", 
                ['ART', 'GD', 'Age', 'Age_Group', 'RD', 'RD_90'],
                is_nlic=True
            )
            
            if lost_display is not None:
                # Individual download for Lost to Follow Up
                csv_data = lost_display.to_csv(index=False)
                st.download_button(
                    label="📄 Download Lost to Follow Up List (CSV)",
                    data=csv_data,
                    file_name=f"Lost_to_Follow_Up_{start_date.strftime('%Y%m%d')}_{end_date.strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
        
        with sub_tab2:
            st.markdown("""
            <div class="patient-list-container patient-list-container-nlic">
                <h4>🟠 Transfer Out Clients</h4>
                <p>Clients who transferred out during the reporting week.</p>
            </div>
            """, unsafe_allow_html=True)
            
            transfer_display = display_patient_list(
                transfer_out, 
                "Transfer Out", 
                ['ART', 'GD', 'Age', 'Age_Group', 'TO'],
                is_nlic=True
            )
            
            if transfer_display is not None:
                csv_data = transfer_display.to_csv(index=False)
                st.download_button(
                    label="📄 Download Transfer Out List (CSV)",
                    data=csv_data,
                    file_name=f"Transfer_Out_{start_date.strftime('%Y%m%d')}_{end_date.strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
        
        with sub_tab3:
            st.markdown("""
            <div class="patient-list-container patient-list-container-nlic">
                <h4>⚫ Deceased Clients</h4>
                <p>Clients reported deceased during the reporting week.</p>
            </div>
            """, unsafe_allow_html=True)
            
            deceased_display = display_patient_list(
                deceased, 
                "Deceased", 
                ['ART', 'GD', 'Age', 'Age_Group', 'DD'],
                is_nlic=True
            )
            
            if deceased_display is not None:
                csv_data = deceased_display.to_csv(index=False)
                st.download_button(
                    label="📄 Download Deceased List (CSV)",
                    data=csv_data,
                    file_name=f"Deceased_{start_date.strftime('%Y%m%d')}_{end_date.strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
    
    # =========================
    # TAB 3: Download All
    # =========================
    with tab3:
        st.markdown("### 📥 Download All NLIC Patient Lists")
        st.markdown("Download all NLIC patient lists in a single Excel workbook with separate sheets.")
        
        # Summary of what will be downloaded
        col1, col2, col3 = st.columns(3)
        with col1:
            st.info(f"**Lost to Follow Up**\n\n{len(lost_followup)} clients")
        with col2:
            st.info(f"**Transfer Out**\n\n{len(transfer_out)} clients")
        with col3:
            st.info(f"**Deceased**\n\n{len(deceased)} clients")
        
        st.markdown("---")
        
        # Create Excel workbook
        excel_data = create_excel_download(lost_followup, transfer_out, deceased, start_date, end_date)
        
        # Download button
        st.download_button(
            label="📊 Download All NLIC Lists (Excel)",
            data=excel_data,
            file_name=f"NLIC_Patient_Lists_{start_date.strftime('%Y%m%d')}_{end_date.strftime('%Y%m%d')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
            help="Download an Excel file with separate sheets for Lost to Follow Up, Transfer Out, and Deceased clients"
        )
        
        # Additional information
        st.markdown("""
        <div class="info-box">
            <strong>📋 Excel Workbook Contents:</strong><br>
            • <strong>Lost to Follow Up</strong> - Clients whose RD makes 90 days in the reporting week<br>
            • <strong>Transfer Out</strong> - Clients who transferred out during the reporting week<br>
            • <strong>Deceased</strong> - Clients reported deceased during the reporting week<br>
            • <strong>Summary</strong> - Summary statistics for all NLIC indicators
        </div>
        """, unsafe_allow_html=True)
        
        # Preview of what's included
        with st.expander("📊 Preview Excel Workbook Structure"):
            st.markdown("""
            **Lost to Follow Up Sheet:**
            - ART Number
            - Gender
            - Age
            - Age Group
            - RD Date
            - 90-Day Mark
            
            **Transfer Out Sheet:**
            - ART Number
            - Gender
            - Age
            - Age Group
            - Transfer Out Date
            
            **Deceased Sheet:**
            - ART Number
            - Gender
            - Age
            - Age Group
            - Deceased Date
            
            **Summary Sheet:**
            - Indicator
            - Count
            - Reporting Week
            """)
    
    # =========================
    # Footer
    # =========================
    
    st.markdown("""
    <div class="footer">
        <strong>Developed by Steven Ssegirinya</strong> • Data Assistant • Kalangala Health Centre IV<br>
        <span style="font-size: 0.8rem;">Version 2.0 • Data for decision making • NLIC indicators included</span>
    </div>
    """, unsafe_allow_html=True)

else:
    # Display placeholder when no file is uploaded
    st.info("""
    ### 👋 Welcome to the ART Client Monitoring Dashboard
    
    **To get started:**
    1. Upload an ART extract Excel file using the sidebar
    2. Select the reporting week (Sunday to Saturday)
    3. View automatic calculations and visualizations
    
    **The dashboard will display:**
    - Key performance indicators
    - NLIC (Net Loss In Care) indicators
    - Demographic breakdowns
    - Weekly trends and patterns
    - Downloadable reports
    
    **Supported indicators:**
    - Appointments
    - Missed appointments
    - Follow-ups
    - RTT (Return to Treatment)
    - Tx New (New Initiations)
    - Transfer In
    - Refills
    - Total Initiated
    - **NLIC: Transfer Out, Deceased, Lost to Follow Up**
    """)
    
    # Display sample KPI cards
    st.markdown("### 📊 Sample Dashboard Preview")
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    
    sample_data = [
        ("Appointments", 245, "#1a5f3a"),
        ("Missed", 31, "#f44336"),
        ("RTT", 6, "#ff9800"),
        ("Tx New", 15, "#2196f3"),
        ("Transfer In", 3, "#9c27b0"),
        ("Refills", 197, "#4caf50")
    ]
    
    for idx, (label, value, color) in enumerate(sample_data):
        with [col1, col2, col3, col4, col5, col6][idx]:
            st.markdown(create_kpi_card(label, value, color), unsafe_allow_html=True)
    
    st.markdown("### ⚠️ Sample NLIC Indicators")
    col1, col2, col3, col4 = st.columns(4)
    
    sample_nlic = [
        ("Transfer Out", 8, "#bf360c"),
        ("Deceased", 3, "#e65100"),
        ("Lost to Follow Up", 12, "#ff6d00"),
        ("Total NLIC", 23, "#d32f2f")
    ]
    
    for idx, (label, value, color) in enumerate(sample_nlic):
        with [col1, col2, col3, col4][idx]:
            st.markdown(create_kpi_card(label, value, color, True), unsafe_allow_html=True)
    
    st.markdown("""
    <div class="footer">
        <strong>Developed by Steven Ssegirinya</strong> • Data Assistant • Kalangala Health Centre IV<br>
        <span style="font-size: 0.8rem;">Version 2.0 • Upload data to get started</span>
    </div>
    """, unsafe_allow_html=True)
