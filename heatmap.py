import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from scipy.stats import norm
import plotly.graph_objects as go

#setting page configurations
st.set_page_config(
    page_title = 'Black-Scholes Option Pricing',
    page_icon = '📊',
    layout = 'wide',
    initial_sidebar_state = 'auto'
)

#title and intro
st.title('📊 Black Scholes Option Pricing Heatmap')
st.markdown('''
This app calculates the theoreticcal price of European call and put options using the Black-Scholes model.
''')

#Black-Scholes Functions
def black_scholes_call(S, K, T, r, sigma):
    '''
    Calculates the price of a European call option using the Black-Scholes model

    Parameters:
    S (float): Current stock price
    K (float): Strike Price
    T (float): Time to expiry
    r (float): Risk-free rate (annual)
    sigma (float): Volatility of underlying asset

    Returns:
    float: Theoretical call option price
    '''
    if sigma <= 0 or T <= 0: #Handeling cases for zero or negative volatility/time
        return 0.0

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    call_price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    return call_price

def black_scholes_put(S, K, T, r, sigma):
    
    if sigma <= 0 or T <= 0: # Handling cases for zero or negative volatility/time
        return 0.0

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    put_price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
    return put_price

with st.sidebar:
    st.header('Input Parameters')
    st.markdown('Adjust the parameters below to see their effect on option prices.')

    S = st.number_input(
        'Currnet Stock Price (S)',
        min_value = 0.01,
        value = 100.0,
        step = 0.1,
        format = '%.2f',
        help = 'The current market price of the underlying asset.'
    )
    K = st.number_input(
        'Strike Price (K)',
        min_value = 0.01,
        value = 100.0,
        step = 0.1,
        format = '%.2f',
        help = 'The current market price of the underlying asset.'
    )
    T = st.number_input(
        'Time to Expiry (T) in years',
        min_value=0.01,
        max_value=10.0,
        value=1.0,
        step=0.01,
        format='%.2f',
        help='The remaining life of the option, expressed in years.'
    )
    sigma = st.number_input(
        'Volatility (σ) (e.g., 0.20 for 20%)',
        min_value=0.01,
        max_value=1.0, # Volatility typically doesn't exceed 100% in practical scenarios for direct input
        value=0.20,
        step=0.01,
        format='%.2f',
        help='The annualized standard deviation of the assets returns. Enter as a decimal (e.g., 0.20 for 20%).'
    )
    r = st.number_input(
        'Risk-Free Interest Rate (r) (e.g., 0.05 for 5%)',
        min_value=0.0,
        max_value=0.20, # Max value can be adjusted as needed
        value=0.05,
        step=0.001,
        format='%.3f',
        help='The annualized risk-free interest rate, corresponding to the options maturity. Enter as a decimal (e.g., 0.05 for 5%).'
    ) # block ends

    st.markdown('---') # Separator for heatmap parameters
    st.header('Heatmap Parameters') # X and Y axis

    min_spot_price_heatmap = st.number_input(
        'Min Spot Price for Heatmap',
        min_value=1.0,
        value=70.0, # Default based on your previous request
        step=1.0,
        format='%.2f',
        help='Minimum asset price for the heatmap X-axis.'
    )
    max_spot_price_heatmap = st.number_input(
        'Max Spot Price for Heatmap',
        min_value=1.0,
        value=120.0, # Default based on your previous request
        step=1.0,
        format='%.2f',
        help='Maximum asset price for the heatmap X-axis.'
    )

    # st.slider is generally better for ranges as it gives visual feedback
    min_vol_heatmap = st.slider(
        'Min Volatility for Heatmap',
        min_value=0.0,
        max_value=1.0, # Assuming max practical volatility
        value=0.10, # Default as seen in the example
        step=0.01,
        format='%.2f',
        help='Minimum volatility for the heatmap Y-axis.'
    )
    max_vol_heatmap = st.slider(
        'Max Volatility for Heatmap',
        min_value=0.0,
        max_value=1.0,
        value=0.30, # Default as seen in the example
        step=0.01,
        format='%.2f',
        help='Maximum volatility for the heatmap Y-axis.'
    )

# calculates option fair values
if S > 0 and K > 0 and T > 0 and sigma >= 0 and r >= 0:
    call_val = black_scholes_call(S, K, T, r, sigma)
    put_val = black_scholes_put(S, K, T, r, sigma)
else:
    call_val = 0.0
    put_val = 0.0
        
st.subheader('Calculated Option Fair Values')
col_call_calc, col_put_calc = st.columns(2)

with col_call_calc:
    st.markdown(
        f'''
        <div style='background-color:#4CAF50; padding: 15px; border-radius: 10px; text-align: center; margin-bottom: 10px;'>
            <h3 style='color:white; margin:0;'>CALL Value</h3>
            <h1 style='color:white; margin:0;'>${call_val:,.2f}</h1>
        </div>
        ''',
        unsafe_allow_html=True    
    )
with col_put_calc:
    st.markdown(
        f'''
        <div style='background-color:#F44336; padding: 15px; border-radius: 10px; text-align: center; margin-bottom: 10px;'>
            <h3 style='color:white; margin:0;'>PUT Value</h3>
            <h1 style='color:white; margin:0;'>${put_val:,.2f}</h1>
        </div>
        ''',
        unsafe_allow_html=True
    )

st.markdown('---')

heatmap_col1, heatmap_col2 = st.columns(2) # Changed to just 2 columns for side-by-side heatmaps

# Define ranges for heatmap axes
# Use current S and sigma as the center of our ranges
 # 10 points from 70% to 120% of current S
s_range = np.linspace(min_spot_price_heatmap, max_spot_price_heatmap, 10) # Now uses sidebar inputs
sigma_range = np.linspace(min_vol_heatmap, max_vol_heatmap, 10) # Now uses sidebar inputs

# Initialize matrices to store call and put prices for the heatmap
call_prices_matrix = np.zeros((len(sigma_range), len(s_range)))
put_prices_matrix = np.zeros((len(sigma_range), len(s_range)))

# Populate the matrices by iterating through all combinations
# These loops were moved here to ensure matrices are populated before use.
for i, current_sigma in enumerate(sigma_range):
    for j, current_S in enumerate(s_range):
        call_prices_matrix[i, j] = black_scholes_call(current_S, K, T, r, current_sigma)
        put_prices_matrix[i, j] = black_scholes_put(current_S, K, T, r, current_sigma)


with heatmap_col1:
    st.subheader("Call Option Price Heatmap")
    fig_call = go.Figure(data=go.Heatmap(
            z=call_prices_matrix,
            x=s_range,
            y=sigma_range,
            colorscale='RdYlGn', # #Red (low value) to Yellow (medium) to Green (high value) for calls
            colorbar=dict(title='Call Price ($)'),
            text=np.array([[f"{val:.2f}" for val in row] for row in call_prices_matrix]), # Text for each cell
            texttemplate="%{text}",
            textfont={"size": 12, "color": "black"}, # <-- CHANGED (color from black to white)
            xgap=1,
            ygap=1,
        ))
    fig_call.update_layout(
        xaxis_title='Spot Price (S)',
        yaxis_title='Volatility (σ)',
        hovermode='closest', # Shows data on hover
        title_text=f'Call Option Prices (K={K}, T={T}, r={r})',
        # Added grid lines to the layout
        xaxis=dict(showgrid=True, gridwidth=1, gridcolor='black'),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='black'),
    )
    st.plotly_chart(fig_call, use_container_width=True) # Makes the plot responsive

# Create Put Option Heatmap
with heatmap_col2:
    st.subheader('Put Option Price Heatmap')
    fig_put = go.Figure(data=go.Heatmap(
            z=put_prices_matrix,
            x=s_range,
            y=sigma_range,
            colorscale='RdYlGn', # Reversed color gradient: Green (low value) to Yellow to Red (high value) for puts
            colorbar=dict(title='Put Price ($)'),
            text=np.array([[f"{val:.2f}" for val in row] for row in put_prices_matrix]), # Text for each cell
            texttemplate="%{text}",
            textfont={"size": 12, "color": "black"}, # <-- CHANGED (color from black to white)
            xgap=1, # <-- NEW
            ygap=1, # <-- NEW
        ))
    fig_put.update_layout(
        xaxis_title='Spot Price (S)',
        yaxis_title='Volatility (σ)',
        hovermode='closest',
        title_text=f'Put Option Prices (K={K}, T={T}, r={r})',
        xaxis=dict(showgrid=True, gridwidth=1, gridcolor='black'),
        yaxis=dict(showgrid=True, gridwidth=1, gridcolor='black'),
    )
    st.plotly_chart(fig_put, use_container_width=True) # Makes the plot responsive

st.markdown('---')