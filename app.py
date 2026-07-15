import streamlit as st
import pandas as pd

# Set layout configurations
st.set_page_config(page_title="AromaMatch AI Platform", layout="wide")

# High-End Colorful Luxury UI with Auto-Scroll & High-Contrast Interactive Hover Elements
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Montserrat:wght@400;600;700&display=swap');
    
    /* 1. Stunning Vibrant Colorful Luxury Perfume Backdrop */
    .stApp {
        background-image: linear-gradient(to bottom, rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0.75)), 
                          url('https://images.unsplash.com/photo-1592945403244-b3fbafd7f539?auto=format&fit=crop&q=80&w=1600');
        background-attachment: fixed;
        background-size: cover;
        background-position: center;
    }
    
    /* Typography Rules with Heavy Shadows for Premium Contrast */
    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        letter-spacing: 2px;
        color: #ffffff !important;
        font-weight: 700 !important;
        text-shadow: 0 4px 15px rgba(0,0,0,0.8);
    }
    
    div, p, span, label {
        font-family: 'Montserrat', sans-serif !important;
    }
    
    /* Perfect Dropdown Box Visibility Fixes */
    div[data-baseweb="select"] * {
        color: #111111 !important;
        background-color: #ffffff !important;
        font-weight: 600 !important;
    }
    div[data-testid="stSelectbox"] label p {
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 15px !important;
        text-shadow: 0 2px 8px rgba(0,0,0,0.5);
    }
    
    /* 2. Premium Translucent Blurry Header Panel */
    .hero-container {
        background: rgba(0, 0, 0, 0.6);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        padding: 50px 20px;
        border-radius: 12px;
        text-align: center;
        margin-bottom: 35px;
        box-shadow: 0 15px 35px rgba(0,0,0,0.6);
        border: 2px solid #ffcc00;
        animation: fadeInDown 0.8s ease-out;
    }
    
    .hero-title {
        color: #ffffff !important;
        font-size: 50px !important;
        letter-spacing: 6px;
        text-transform: uppercase;
        text-shadow: 0 0 20px rgba(255, 204, 0, 0.4);
    }
    
    .hero-subtitle {
        color: #ffcc00 !important;
        font-size: 14px !important;
        letter-spacing: 5px;
        text-transform: uppercase;
        font-weight: 600;
    }
    
    /* Solid High-Contrast Metric Panels */
    div[data-testid="stMetric"] {
        background-color: #111111 !important;
        border: 2px solid #333333 !important;
        padding: 18px !important;
        border-radius: 8px;
        text-align: center;
        box-shadow: 0 10px 25px rgba(0,0,0,0.5);
    }
    div[data-testid="stMetricLabel"] p {
        font-size: 11px !important;
        text-transform: uppercase !important;
        letter-spacing: 1.5px !important;
        color: #ffcc00 !important;
        font-weight: 700;
    }
    div[data-testid="stMetricValue"] div {
        font-size: 16px !important;
        font-weight: 700 !important;
        color: #ffffff !important;
    }
    
    /* Vibrant Gold Action Execution Button */
    div.stButton > button {
        background: linear-gradient(135deg, #ffcc00 0%, #ff9900 100%) !important;
        color: #000000 !important;
        font-weight: 700 !important;
        border: none !important;
        padding: 16px 50px !important;
        font-family: 'Cinzel', serif !important;
        font-size: 16px !important;
        letter-spacing: 2px;
        border-radius: 4px;
        text-transform: uppercase;
        transition: all 0.3s ease !important;
        margin: 30px auto !important;
        display: block !important;
        box-shadow: 0 8px 25px rgba(255,153,0,0.4) !important;
    }
    div.stButton > button:hover {
        background: #ffffff !important;
        color: #000000 !important;
        transform: scale(1.04);
        box-shadow: 0 12px 30px rgba(255,255,255,0.4) !important;
    }
    
    /* 3. Solid Colorful Base Cards with Instant Color-Changing Hover Logic */
    .rec-card {
        background-color: #111111; /* Solid dark color for strong contrast pop */
        border: 2px solid #222222;
        padding: 28px 20px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 15px 35px rgba(0,0,0,0.7);
        transition: all 0.35s cubic-bezier(0.25, 1, 0.5, 1);
        animation: fadeInUp 0.7s ease-out both;
    }
    
    /* Dynamic Hover Transition: Turns into striking vibrant gold background */
    .rec-card:hover {
        background-color: #ffcc00 !important;
        border-color: #ffffff;
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 20px 40px rgba(255, 204, 0, 0.4);
    }
    
    /* Title text swap behavior on card hover */
    .rec-title {
        font-family: 'Cinzel', serif !important;
        font-size: 17px !important;
        color: #ffffff !important;
        margin-bottom: 15px !important;
        font-weight: 700;
        min-height: 48px;
        transition: color 0.3s ease;
    }
    .rec-card:hover .rec-title {
        color: #000000 !important;
    }
    
    .rec-divider {
        height: 2px;
        background: #ffcc00;
        width: 50px;
        margin: 12px auto;
        transition: background 0.3s ease, width 0.3s ease;
    }
    .rec-card:hover .rec-divider {
        background: #000000;
        width: 100px;
    }
    
    .rec-meta {
        font-size: 13px !important;
        color: #cccccc !important;
        margin: 6px 0 !important;
        transition: color 0.3s ease;
    }
    .rec-card:hover .rec-meta {
        color: #111111 !important;
    }
    
    .rec-meta b {
        color: #ffcc00 !important;
        font-weight: 700;
        text-transform: uppercase;
        font-size: 10px;
        letter-spacing: 1px;
    }
    .rec-card:hover .rec-meta b {
        color: #000000 !important;
    }
    
    .rec-cluster {
        font-size: 10px !important;
        font-weight: 700 !important;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #ffcc00 !important;
        margin-top: 18px !important;
        border: 1px solid #ffcc00;
        padding: 4px 10px;
        display: inline-block;
        transition: all 0.3s ease;
    }
    .rec-card:hover .rec-cluster {
        color: #ffffff !important;
        background-color: #000000;
        border-color: #000000;
    }
    
    /* Custom Keyframe Entrance Rules */
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-25px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(35px); }
        to { opacity: 1; transform: translateY(0); }
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_fast_data():
    df = pd.read_csv(r'C:\Users\MADINA COMPUTERS\Downloads\Perfumes_dataset.csv')
    df.columns = df.columns.str.strip().str.lower()
    
    column_mappings = {
        'perfume': ['perfume', 'name', 'title', 'fragrance'],
        'brand': ['brand', 'company', 'make'],
        'scent_category': ['scent_category', 'category', 'notes', 'scent'],
        'target_class': ['target_class', 'gender', 'target', 'audience']
    }
    
    for standard_name, options in column_mappings.items():
        for opt in options:
            if opt in df.columns and standard_name not in df.columns:
                df = df.rename(columns={opt: standard_name})
                break
                
    for col in ['perfume', 'brand', 'scent_category', 'target_class']:
        if col not in df.columns:
            df[col] = ''

    df = df.dropna(subset=['perfume']).reset_index(drop=True)
    df = df.fillna('')
    
    if 'cluster_id' not in df.columns:
        df['cluster_id'] = 0
        
    return df

df = load_fast_data()

# Hero Header Display
st.markdown("""
    <div class="hero-container">
        <div class="hero-title">AromaMatch AI</div>
        <div class="hero-subtitle">Vibrant Production Intelligence Engine</div>
    </div>
""", unsafe_allow_html=True)

st.markdown("<h3 style='font-size: 18px; margin-bottom: 12px;'>Select Your Olfactory Signature</h3>", unsafe_allow_html=True)
target_perfume = st.selectbox("Select Olfactory Signature", df['perfume'].unique(), label_visibility="collapsed")

target_row = df[df['perfume'] == target_perfume].iloc[0]

t_brand = str(target_row['brand']).strip().title()
t_cat = str(target_row['scent_category']).strip().title()
t_target = str(target_row['target_class']).strip().title()

if t_brand in ['', 'Unknown']: t_brand = 'Universal Baseline'
if t_cat in ['', 'Unknown']: t_cat = 'Signature Blend'
if t_target in ['', 'Unknown']: t_target = 'Unisex'

# Main Metrics Dashboard
st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Brand Baseline", t_brand)
col2.metric("Scent Category", t_cat)
col3.metric("Target Class", t_target)
col4.metric("Concentration", "EDP")
col5.metric("Scent Group", f"Cluster {int(target_row['cluster_id']) + 1}")

st.markdown("<div style='margin-top: 25px;'></div>", unsafe_allow_html=True)

# Generate Recommendation State Tracker
if st.button("Discover Curated Matches"):
    # 4. INSTANT AUTO-SCROLL HTML & JS INJECTION ANCHOR
    # This automatically lands your viewpoint directly on the recommendations headline immediately!
    st.markdown("""
        <div id="recommendation-target"></div>
        <script>
            document.getElementById('recommendation-target').scrollIntoView({behavior: 'smooth'});
        </script>
    """, unsafe_allow_html=True)
    
    st.markdown("<h2 style='text-align: center; margin-top: 10px; margin-bottom: 40px; color: #ffcc00 !important; font-size: 28px;'>Exquisite Curated Matches</h2>", unsafe_allow_html=True)
    
    recommendations = df[(df['scent_category'] == target_row['scent_category']) & (df['perfume'] != target_perfume)].head(5)
    
    if len(recommendations) < 5:
        recommendations = df[df['perfume'] != target_perfume].head(5)

    cols = st.columns(5)
    
    # Render cards cleanly with active staggered intervals
    for i, (col, (_, rec)) in enumerate(zip(cols, recommendations.iterrows())):
        rec_brand = str(rec['brand']).strip().title()
        rec_cat = str(rec['scent_category']).strip().title()
        rec_target = str(rec['target_class']).strip().title()
        
        if rec_brand in ['', 'Unknown']: rec_brand = 'Premium'
        if rec_cat in ['', 'Unknown']: rec_cat = 'Signature Blend'
        if rec_target in ['', 'Unknown']: rec_target = 'Unisex'
        
        with col:
            st.markdown(f"""
            <div class="rec-card" style="animation-delay: {i * 0.12}s;">
                <div class="rec-title">{str(rec['perfume']).title()}</div>
                <div class="rec-divider"></div>
                <p class="rec-meta"><b>Brand</b><br>{rec_brand}</p>
                <p class="rec-meta"><b>Category</b><br>{rec_cat}</p>
                <p class="rec-meta"><b>Target</b><br>{rec_target}</p>
                <div class="rec-cluster">Cluster {int(rec['cluster_id']) + 1}</div>
            </div>
            """, unsafe_allow_html=True)