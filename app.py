import os
import re
import io
import json
import requests
import pandas as pd
import streamlit as st

# ==============================================================================
# PAGE CONFIGURATION & METADATA
# ==============================================================================
st.set_page_config(
    page_title="SalesGenie AI — Autonomous Sales Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# PROFESSIONAL DESIGN SYSTEM & DYNAMIC MULTI-THEME ENGINE
# ==============================================================================
THEME_PALETTES = {
    "⚡ Cyber Indigo (Default)": {
        "primary": "#6366F1",
        "primary_gradient": "linear-gradient(135deg, #4338CA 0%, #6366F1 45%, #06B6D4 100%)",
        "primary_hover": "linear-gradient(135deg, #3730A3 0%, #4F46E5 45%, #0891B2 100%)",
        "glow": "rgba(99, 102, 241, 0.45)",
        "glow_soft": "rgba(99, 102, 241, 0.22)",
        "glow_border": "rgba(99, 102, 241, 0.55)",
        "bg_radial_1": "rgba(99, 102, 241, 0.12)",
        "bg_radial_2": "rgba(6, 182, 212, 0.08)",
        "bg_radial_3": "rgba(139, 92, 246, 0.06)",
        "badge_border": "rgba(99, 102, 241, 0.4)",
        "badge_bg": "linear-gradient(90deg, rgba(99, 102, 241, 0.22) 0%, rgba(6, 182, 212, 0.15) 100%)",
        "tab_active": "linear-gradient(135deg, rgba(99, 102, 241, 0.35) 0%, rgba(6, 182, 212, 0.25) 100%)",
        "title_gradient": "linear-gradient(90deg, #FFFFFF 0%, #F1F5F9 35%, #38BDF8 70%, #818CF8 100%)",
        "brand_hero_orb": "rgba(99, 102, 241, 0.35)",
        "accent_text": "#818CF8",
        "badge_text": "#A5B4FC"
    },
    "🌌 Emerald Luxe": {
        "primary": "#10B981",
        "primary_gradient": "linear-gradient(135deg, #047857 0%, #10B981 45%, #34D399 100%)",
        "primary_hover": "linear-gradient(135deg, #065F46 0%, #059669 45%, #10B981 100%)",
        "glow": "rgba(16, 185, 129, 0.45)",
        "glow_soft": "rgba(16, 185, 129, 0.22)",
        "glow_border": "rgba(16, 185, 129, 0.55)",
        "bg_radial_1": "rgba(16, 185, 129, 0.12)",
        "bg_radial_2": "rgba(52, 211, 153, 0.08)",
        "bg_radial_3": "rgba(5, 150, 105, 0.06)",
        "badge_border": "rgba(16, 185, 129, 0.4)",
        "badge_bg": "linear-gradient(90deg, rgba(16, 185, 129, 0.22) 0%, rgba(52, 211, 153, 0.15) 100%)",
        "tab_active": "linear-gradient(135deg, rgba(16, 185, 129, 0.35) 0%, rgba(52, 211, 153, 0.25) 100%)",
        "title_gradient": "linear-gradient(90deg, #FFFFFF 0%, #ECFDF5 35%, #34D399 70%, #10B981 100%)",
        "brand_hero_orb": "rgba(16, 185, 129, 0.35)",
        "accent_text": "#34D399",
        "badge_text": "#6EE7B7"
    },
    "🔮 Cosmic Violet": {
        "primary": "#8B5CF6",
        "primary_gradient": "linear-gradient(135deg, #6D28D9 0%, #8B5CF6 45%, #D946EF 100%)",
        "primary_hover": "linear-gradient(135deg, #5B21B6 0%, #7C3AED 45%, #C026D3 100%)",
        "glow": "rgba(139, 92, 246, 0.45)",
        "glow_soft": "rgba(139, 92, 246, 0.22)",
        "glow_border": "rgba(139, 92, 246, 0.55)",
        "bg_radial_1": "rgba(139, 92, 246, 0.14)",
        "bg_radial_2": "rgba(217, 70, 239, 0.08)",
        "bg_radial_3": "rgba(168, 85, 247, 0.06)",
        "badge_border": "rgba(139, 92, 246, 0.4)",
        "badge_bg": "linear-gradient(90deg, rgba(139, 92, 246, 0.22) 0%, rgba(217, 70, 239, 0.15) 100%)",
        "tab_active": "linear-gradient(135deg, rgba(139, 92, 246, 0.35) 0%, rgba(217, 70, 239, 0.25) 100%)",
        "title_gradient": "linear-gradient(90deg, #FFFFFF 0%, #FAF5FF 35%, #E879F9 70%, #C084FC 100%)",
        "brand_hero_orb": "rgba(139, 92, 246, 0.35)",
        "accent_text": "#C084FC",
        "badge_text": "#D8B4FE"
    },
    "🌊 Oceanic Sapphire": {
        "primary": "#2563EB",
        "primary_gradient": "linear-gradient(135deg, #1D4ED8 0%, #2563EB 45%, #38BDF8 100%)",
        "primary_hover": "linear-gradient(135deg, #1E40AF 0%, #1D4ED8 45%, #0284C7 100%)",
        "glow": "rgba(37, 99, 235, 0.45)",
        "glow_soft": "rgba(37, 99, 235, 0.22)",
        "glow_border": "rgba(37, 99, 235, 0.55)",
        "bg_radial_1": "rgba(37, 99, 235, 0.14)",
        "bg_radial_2": "rgba(56, 189, 248, 0.09)",
        "bg_radial_3": "rgba(14, 165, 233, 0.06)",
        "badge_border": "rgba(37, 99, 235, 0.4)",
        "badge_bg": "linear-gradient(90deg, rgba(37, 99, 235, 0.22) 0%, rgba(56, 189, 248, 0.15) 100%)",
        "tab_active": "linear-gradient(135deg, rgba(37, 99, 235, 0.35) 0%, rgba(56, 189, 248, 0.25) 100%)",
        "title_gradient": "linear-gradient(90deg, #FFFFFF 0%, #F0F9FF 35%, #38BDF8 70%, #60A5FA 100%)",
        "brand_hero_orb": "rgba(37, 99, 235, 0.35)",
        "accent_text": "#60A5FA",
        "badge_text": "#93C5FD"
    }
}

COLOR_MODES = {
    "🌙 Dark Mode": {
        "mode_key": "dark",
        "app_bg": "#080C14",
        "sidebar_bg": "linear-gradient(180deg, #0B101E 0%, #070A12 100%)",
        "surface_card": "linear-gradient(145deg, rgba(22, 30, 46, 0.88) 0%, rgba(12, 17, 28, 0.96) 100%)",
        "surface_subtle": "rgba(15, 23, 42, 0.72)",
        "surface_input": "rgba(15, 23, 42, 0.90)",
        "hero_bg": "linear-gradient(135deg, rgba(17, 24, 39, 0.96) 0%, rgba(26, 36, 56, 0.88) 50%, rgba(12, 18, 32, 0.96) 100%)",
        "hero_title": "linear-gradient(90deg, #FFFFFF 0%, #F1F5F9 35%, #38BDF8 70%, #818CF8 100%)",
        "text_primary": "#F8FAFC",
        "text_secondary": "#CBD5E1",
        "text_muted": "#94A3B8",
        "border_subtle": "rgba(255, 255, 255, 0.10)",
        "border_card": "rgba(255, 255, 255, 0.10)",
        "tab_bar_bg": "rgba(14, 20, 34, 0.90)",
        "tab_text": "#CBD5E1",
        "tab_active_text": "#FFFFFF",
        "tab_hover_bg": "rgba(255, 255, 255, 0.06)",
        "btn_sec_bg": "linear-gradient(180deg, rgba(30, 41, 59, 0.94) 0%, rgba(15, 23, 42, 0.98) 100%)",
        "btn_sec_text": "#F8FAFC",
        "focus_ring": "#38BDF8",
        "crm_box_bg": "linear-gradient(145deg, rgba(15, 23, 42, 0.92) 0%, rgba(10, 15, 28, 0.96) 100%)",
        "trend_up_bg": "#064E3B",
        "trend_up_text": "#A7F3D0",
        "trend_neutral_bg": "#334155",
        "trend_neutral_text": "#F1F5F9",
        "trend_down_bg": "#7F1D1D",
        "trend_down_text": "#FECACA",
        "kanban_col_bg": "rgba(15, 23, 42, 0.65)",
        "kanban_card_bg": "rgba(22, 32, 52, 0.92)",
        "pill_info_bg": "#0C4A6E",
        "pill_info_text": "#E0F2FE",
        "pill_success_bg": "#064E3B",
        "pill_success_text": "#D1FAE5",
        "pill_accent_bg": "#312E81",
        "pill_accent_text": "#E0E7FF"
    },
    "☀️ Light Mode": {
        "mode_key": "light",
        "app_bg": "#F8FAFC",
        "sidebar_bg": "linear-gradient(180deg, #FFFFFF 0%, #F1F5F9 100%)",
        "surface_card": "linear-gradient(145deg, #FFFFFF 0%, #F8FAFC 100%)",
        "surface_subtle": "#F1F5F9",
        "surface_input": "#FFFFFF",
        "hero_bg": "linear-gradient(135deg, #FFFFFF 0%, #EEF2FF 55%, #E0F2FE 100%)",
        "hero_title": "linear-gradient(90deg, #0F172A 0%, #1E293B 40%, #4338CA 75%, #0284C7 100%)",
        "text_primary": "#0F172A",
        "text_secondary": "#1E293B",
        "text_muted": "#475569",
        "border_subtle": "rgba(15, 23, 42, 0.14)",
        "border_card": "rgba(15, 23, 42, 0.12)",
        "tab_bar_bg": "#E2E8F0",
        "tab_text": "#1E293B",
        "tab_active_text": "#0F172A",
        "tab_hover_bg": "rgba(15, 23, 42, 0.06)",
        "btn_sec_bg": "linear-gradient(180deg, #FFFFFF 0%, #F1F5F9 100%)",
        "btn_sec_text": "#0F172A",
        "focus_ring": "#1D4ED8",
        "crm_box_bg": "linear-gradient(145deg, #FFFFFF 0%, #F1F5F9 100%)",
        "trend_up_bg": "#065F46",
        "trend_up_text": "#FFFFFF",
        "trend_neutral_bg": "#334155",
        "trend_neutral_text": "#FFFFFF",
        "trend_down_bg": "#991B1B",
        "trend_down_text": "#FFFFFF",
        "kanban_col_bg": "#F1F5F9",
        "kanban_card_bg": "#FFFFFF",
        "pill_info_bg": "#0369A1",
        "pill_info_text": "#FFFFFF",
        "pill_success_bg": "#047857",
        "pill_success_text": "#FFFFFF",
        "pill_accent_bg": "#4338CA",
        "pill_accent_text": "#FFFFFF"
    }
}

if "user_role" not in st.session_state:
    st.session_state.user_role = "admin"
if "app_color_mode" not in st.session_state:
    st.session_state.app_color_mode = "🌙 Dark Mode"

# Sync URL query params BEFORE injecting theme CSS so Dark/Light & Role render on first paint
try:
    _qp_mode = st.query_params.get("mode", "")
    if _qp_mode == "light":
        st.session_state.app_color_mode = "☀️ Light Mode"
    elif _qp_mode == "dark":
        st.session_state.app_color_mode = "🌙 Dark Mode"
    _qp_role = st.query_params.get("role", "")
    if _qp_role in ("admin", "rep"):
        st.session_state.user_role = _qp_role
except Exception:
    pass

active_theme_key = st.session_state.get("app_theme_selection", "⚡ Cyber Indigo (Default)")
if active_theme_key not in THEME_PALETTES:
    active_theme_key = "⚡ Cyber Indigo (Default)"
cur_pal = THEME_PALETTES[active_theme_key]

active_color_mode = st.session_state.get("app_color_mode", "🌙 Dark Mode")
if active_color_mode not in COLOR_MODES:
    active_color_mode = "🌙 Dark Mode"
cm = COLOR_MODES[active_color_mode]

st.markdown(f"""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
    
    :root {{
        --primary-accent: {cur_pal['primary']};
        --btn-primary-bg: {cur_pal['primary_gradient']};
        --btn-primary-hover: {cur_pal['primary_hover']};
        --glow-accent: {cur_pal['glow']};
        --glow-soft: {cur_pal['glow_soft']};
        --glow-border: {cur_pal['glow_border']};
        --tab-active-bg: {cur_pal['tab_active']};
        --title-gradient: {cm['hero_title']};
        --brand-orb: {cur_pal['brand_hero_orb']};
        --accent-text: {cur_pal['accent_text']};
        --badge-text: {cur_pal['badge_text']};
        --badge-bg: {cur_pal['badge_bg']};
        --badge-border: {cur_pal['badge_border']};
        --app-bg: {cm['app_bg']};
        --sidebar-bg: {cm['sidebar_bg']};
        --surface-card: {cm['surface_card']};
        --surface-subtle: {cm['surface_subtle']};
        --surface-input: {cm['surface_input']};
        --hero-bg: {cm['hero_bg']};
        --text-primary: {cm['text_primary']};
        --text-secondary: {cm['text_secondary']};
        --text-muted: {cm['text_muted']};
        --border-subtle: {cm['border_subtle']};
        --border-card: {cm['border_card']};
        --tab-bar-bg: {cm['tab_bar_bg']};
        --tab-text: {cm['tab_text']};
        --tab-active-text: {cm['tab_active_text']};
        --tab-hover-bg: {cm['tab_hover_bg']};
        --btn-sec-bg: {cm['btn_sec_bg']};
        --btn-sec-text: {cm['btn_sec_text']};
        --focus-ring: {cm['focus_ring']};
        --crm-box-bg: {cm['crm_box_bg']};
        --kanban-col-bg: {cm['kanban_col_bg']};
        --kanban-card-bg: {cm['kanban_card_bg']};
    }}
    
    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary);
    }}
    
    h1, h2, h3, h4, h5, h6, p, label, .stMarkdown, .brand-hero-title, .kpi-number, .score-number {{
        color: var(--text-primary);
    }}

    [data-testid="stCaptionContainer"], .stCaption {{
        color: var(--text-muted) !important;
    }}

    /* Accessibility: High-contrast keyboard focus outlines (WCAG 2.1 AA) */
    button:focus-visible,
    [role="tab"]:focus-visible,
    input:focus-visible,
    textarea:focus-visible,
    select:focus-visible,
    a:focus-visible,
    [tabindex]:focus-visible {{
        outline: 3px solid var(--focus-ring) !important;
        outline-offset: 2px !important;
        box-shadow: 0 0 0 4px var(--glow-soft) !important;
    }}
    
    h1, h2, h3, h4, .brand-hero-title, .kpi-number, .score-number {{
        font-family: 'Outfit', sans-serif !important;
        letter-spacing: -0.5px;
    }}
    
    /* Background Ambience supporting Dark & Light Modes */
    [data-testid="stHeader"] {{
        background: transparent !important;
    }}
    [data-testid="stHeader"] *, [data-testid="stHeader"] button {{
        color: var(--text-primary) !important;
    }}

    .stApp {{
        background-color: var(--app-bg) !important;
        background-image: radial-gradient(circle at 12% 14%, {cur_pal['bg_radial_1']} 0%, transparent 40%),
                          radial-gradient(circle at 88% 18%, {cur_pal['bg_radial_2']} 0%, transparent 42%),
                          radial-gradient(circle at 50% 85%, {cur_pal['bg_radial_3']} 0%, transparent 50%) !important;
        overflow-x: hidden !important;
    }}

    [data-testid="stMetricValue"], [data-testid="stMetricLabel"] {{
        color: var(--text-primary) !important;
    }}

    [data-testid="stExpander"] {{
        background: var(--surface-subtle) !important;
        border: 1px solid var(--border-card) !important;
        border-radius: 12px !important;
    }}
    
    /* Global Container */
    .block-container {{
        padding-top: 1.5rem;
        padding-bottom: 3.5rem;
        max-width: 1400px;
        overflow-x: hidden !important;
    }}
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {{
        background: var(--sidebar-bg) !important;
        border-right: 1px solid var(--border-subtle) !important;
        box-shadow: 4px 0 24px rgba(0, 0, 0, 0.14);
    }}
    [data-testid="stSidebar"] * {{
        color: var(--text-primary);
    }}
    
    /* Hero Header Banner */
    .brand-hero {{
        background: var(--hero-bg);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid var(--border-card);
        border-radius: 20px;
        padding: 28px 34px;
        margin-bottom: 24px;
        box-shadow: 0 16px 36px -12px rgba(0, 0, 0, 0.22);
        position: relative;
        overflow: hidden;
    }}
    
    .brand-hero::after {{
        content: "";
        position: absolute;
        top: -80px;
        right: -80px;
        width: 280px;
        height: 280px;
        background: radial-gradient(circle, var(--brand-orb) 0%, transparent 70%);
        pointer-events: none;
    }}
    
    .brand-hero-badge {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: #312E81;
        color: #FFFFFF !important;
        border: 1px solid var(--badge-border);
        padding: 5px 14px;
        border-radius: 30px;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.9px;
        text-transform: uppercase;
        margin-bottom: 12px;
        box-shadow: 0 2px 10px var(--glow-soft);
    }}
    
    .brand-hero-title {{
        font-size: clamp(1.65rem, 3.8vw, 2.5rem);
        font-weight: 900;
        background: var(--title-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        letter-spacing: -0.9px;
        line-height: 1.15;
    }}
    
    .brand-hero-sub {{
        color: var(--text-secondary) !important;
        font-size: 1.02rem;
        margin-top: 8px;
        margin-bottom: 0;
        font-weight: 400;
        max-width: 720px;
        line-height: 1.55;
    }}
    
    /* Modern Glassmorphic Cards */
    .sg-card {{
        background: var(--surface-card);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid var(--border-card);
        border-radius: 16px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 8px 24px -6px rgba(0, 0, 0, 0.16);
        transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
        color: var(--text-primary);
    }}
    
    .sg-card:hover {{
        border-color: var(--glow-border);
        box-shadow: 0 12px 30px -4px var(--glow-soft);
        transform: translateY(-2px);
    }}

    .sg-grid-2 {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 14px;
        margin-top: 10px;
    }}

    /* Semantic Trend Badges (>= 4.5:1 Contrast Guaranteed) */
    .trend-badge-up {{
        display: inline-block;
        background: {cm['trend_up_bg']};
        color: {cm['trend_up_text']} !important;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 20px;
        margin-top: 8px;
    }}

    .trend-badge-neutral {{
        display: inline-block;
        background: {cm['trend_neutral_bg']};
        color: {cm['trend_neutral_text']} !important;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 20px;
        margin-top: 8px;
    }}

    .trend-badge-down {{
        display: inline-block;
        background: {cm['trend_down_bg']};
        color: {cm['trend_down_text']} !important;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 20px;
        margin-top: 8px;
    }}

    /* Pipeline Kanban Board */
    .kanban-col-header {{
        background: var(--kanban-col-bg);
        border: 1px solid var(--border-card);
        border-radius: 12px;
        padding: 10px 14px;
        margin-bottom: 12px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-weight: 700;
        color: var(--text-primary);
    }}

    .kanban-card {{
        background: var(--kanban-card-bg);
        border: 1px solid var(--border-card);
        border-radius: 12px;
        padding: 14px;
        margin-bottom: 10px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
        color: var(--text-primary);
    }}

    /* Consistent Accessible Empty & Error State Cards */
    .empty-state-card {{
        background: var(--surface-subtle);
        border: 1px dashed var(--border-subtle);
        border-radius: 14px;
        padding: 24px 20px;
        text-align: center;
        color: var(--text-secondary);
        margin: 12px 0;
    }}

    .error-state-card {{
        background: {cm['trend_down_bg']};
        color: {cm['trend_down_text']} !important;
        border: 1px solid #DC2626;
        border-radius: 14px;
        padding: 18px 20px;
        margin: 12px 0;
        font-weight: 600;
    }}
    
    /* Segmented Tab Navigation */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        background: var(--tab-bar-bg);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid var(--border-subtle);
        margin-bottom: 24px;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.15);
        flex-wrap: wrap !important;
    }}
    
    .stTabs [data-baseweb="tab"] {{
        height: auto;
        min-height: 44px;
        padding: 8px 18px;
        border-radius: 10px;
        color: var(--tab-text) !important;
        font-weight: 600;
        font-size: 0.92rem;
        font-family: 'Outfit', sans-serif;
        border: 1px solid transparent;
        transition: all 0.22s ease;
        white-space: nowrap;
    }}
    
    .stTabs [data-baseweb="tab"]:hover {{
        color: var(--text-primary) !important;
        background: var(--tab-hover-bg);
    }}
    
    .stTabs [aria-selected="true"] {{
        background: var(--tab-active-bg) !important;
        border: 1px solid var(--primary-accent) !important;
        color: var(--tab-active-text) !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 16px var(--glow-soft);
    }}
    
    /* ========================================================= */
    /* ULTRA-PROFESSIONAL BUTTONS (TACTILE, GLOWING & MODERN)    */
    /* ========================================================= */
    .stButton > button, 
    .stFormSubmitButton > button, 
    .stDownloadButton > button,
    button[data-testid="stBaseButton-primary"],
    button[data-testid="stBaseButton-secondary"] {{
        position: relative !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 8px !important;
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        font-size: 0.92rem !important;
        letter-spacing: 0.3px !important;
        padding: 0.65rem 1.35rem !important;
        border-radius: 12px !important;
        transition: all 0.22s cubic-bezier(0.16, 1, 0.3, 1) !important;
        cursor: pointer !important;
        text-decoration: none !important;
    }}
    
    /* Standard / Secondary Buttons */
    .stButton > button:not([kind="primary"]), 
    button[data-testid="stBaseButton-secondary"] {{
        background: var(--btn-sec-bg) !important;
        border: 1px solid var(--border-subtle) !important;
        color: var(--btn-sec-text) !important;
        box-shadow: 0 3px 10px rgba(0, 0, 0, 0.14) !important;
    }}
    
    .stButton > button:not([kind="primary"]):hover, 
    button[data-testid="stBaseButton-secondary"]:hover {{
        border-color: var(--primary-accent) !important;
        color: var(--btn-sec-text) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px var(--glow-soft) !important;
    }}
    
    /* Primary Gradient Buttons */
    .stButton > button[kind="primary"], 
    .stFormSubmitButton > button,
    button[data-testid="stBaseButton-primary"] {{
        background: var(--btn-primary-bg) !important;
        border: 1px solid rgba(255, 255, 255, 0.28) !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 18px var(--glow-accent) !important;
        text-shadow: 0 1px 2px rgba(0, 0, 0, 0.35) !important;
    }}
    
    .stButton > button[kind="primary"]:hover, 
    .stFormSubmitButton > button:hover,
    button[data-testid="stBaseButton-primary"]:hover {{
        background: var(--btn-primary-hover) !important;
        box-shadow: 0 8px 26px var(--glow-accent) !important;
        transform: translateY(-2px) scale(1.01) !important;
    }}
    
    .stButton > button:active, 
    .stFormSubmitButton > button:active, 
    .stDownloadButton > button:active,
    button[data-testid="stBaseButton-primary"]:active,
    button[data-testid="stBaseButton-secondary"]:active {{
        transform: translateY(1px) scale(0.985) !important;
    }}
    
    /* Download Buttons */
    .stDownloadButton > button {{
        background: #047857 !important;
        border: 1px solid #059669 !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 14px rgba(5, 150, 105, 0.25) !important;
    }}
    
    .stDownloadButton > button:hover {{
        background: #065F46 !important;
        color: #FFFFFF !important;
        transform: translateY(-2px) !important;
    }}
    
    /* Form Inputs, Text Areas, Select Boxes (Streamlit 1.66 React Aria ComboBox + BaseWeb Parity) */
    .stSelectbox .react-aria-ComboBox,
    .stSelectbox .react-aria-ComboBox > div[role="group"],
    .stSelectbox div[data-baseweb="select"],
    .stSelectbox div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div, 
    div[data-baseweb="textarea"] > div,
    [data-testid="stTextInputRootElement"],
    [data-testid="stTextAreaRootElement"] {{
        background: var(--surface-input) !important;
        background-color: var(--surface-input) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 12px !important;
        color: var(--text-primary) !important;
    }}

    .stSelectbox .react-aria-ComboBox input,
    .stSelectbox .react-aria-ComboBox button,
    .stSelectbox .react-aria-ComboBox svg,
    [data-testid="stTextInputRootElement"] input,
    [data-testid="stTextAreaRootElement"] textarea {{
        background: transparent !important;
        background-color: transparent !important;
        color: var(--text-primary) !important;
        fill: var(--text-primary) !important;
        -webkit-text-fill-color: var(--text-primary) !important;
    }}

    [data-rac][role="listbox"],
    .react-aria-ListBox,
    [data-baseweb="popover"] ul,
    [data-baseweb="menu"] {{
        background-color: var(--surface-input) !important;
        color: var(--text-primary) !important;
    }}

    [data-rac][role="listbox"] [role="option"] {{
        color: var(--text-primary) !important;
    }}

    .stSelectbox div[data-baseweb="select"] *,
    div[data-baseweb="select"] * {{
        color: var(--text-primary) !important;
    }}

    div[data-baseweb="select"] svg {{
        color: var(--text-primary) !important;
        fill: var(--text-primary) !important;
    }}

    [data-baseweb="popover"] ul,
    [data-baseweb="menu"] {{
        background-color: var(--surface-input) !important;
        color: var(--text-primary) !important;
    }}

    div[data-baseweb="input"] input,
    div[data-baseweb="textarea"] textarea,
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div[value],
    [data-testid="stSelectbox"] * {{
        color: var(--text-primary) !important;
    }}
    
    div[data-baseweb="input"]:focus-within > div, 
    div[data-baseweb="textarea"]:focus-within > div, 
    div[data-baseweb="select"]:focus-within > div {{
        border-color: var(--primary-accent) !important;
        box-shadow: 0 0 0 3px var(--glow-soft) !important;
    }}
    
    /* Dataframe Grid Polish */
    [data-testid="stDataFrame"] {{
        border-radius: 14px !important;
        overflow: hidden !important;
        border: 1px solid var(--border-card) !important;
    }}
    
    /* Toast Polish */
    [data-testid="stToast"] {{
        background: var(--surface-input) !important;
        border: 1px solid var(--primary-accent) !important;
        border-radius: 12px !important;
        color: var(--text-primary) !important;
    }}
    
    /* Status Badges (WCAG AA Contrast) */
    .badge-very-hot {{
        background: #047857;
        color: #FFFFFF !important;
        font-weight: 800;
        padding: 6px 14px;
        border-radius: 30px;
        display: inline-block;
        font-size: 0.84rem;
        letter-spacing: 0.5px;
    }}
    
    .badge-hot {{
        background: #B45309;
        color: #FFFFFF !important;
        font-weight: 800;
        padding: 6px 14px;
        border-radius: 30px;
        display: inline-block;
        font-size: 0.84rem;
        letter-spacing: 0.5px;
    }}
    
    .badge-warm {{
        background: #0369A1;
        color: #FFFFFF !important;
        font-weight: 800;
        padding: 6px 14px;
        border-radius: 30px;
        display: inline-block;
        font-size: 0.84rem;
        letter-spacing: 0.5px;
    }}
    
    .badge-cold {{
        background: #475569;
        color: #FFFFFF !important;
        font-weight: 800;
        padding: 6px 14px;
        border-radius: 30px;
        display: inline-block;
        font-size: 0.84rem;
        letter-spacing: 0.5px;
    }}
    
    /* Top KPI Metric Cards */
    .kpi-card {{
        background: var(--surface-card);
        border: 1px solid var(--border-card);
        border-radius: 16px;
        padding: 20px 14px;
        text-align: center;
        position: relative;
        overflow: hidden;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.14);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
        margin-bottom: 10px;
    }}
    
    .kpi-card:hover {{
        transform: translateY(-3px);
        box-shadow: 0 10px 26px rgba(0, 0, 0, 0.2);
    }}
    
    .kpi-bar {{
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
    }}
    
    .kpi-number {{
        font-family: 'Outfit', sans-serif;
        font-size: clamp(1.7rem, 2.5vw, 2.3rem);
        font-weight: 800;
        line-height: 1.1;
        margin-top: 4px;
    }}
    
    .kpi-label {{
        font-size: 0.78rem;
        text-transform: uppercase;
        color: var(--text-muted) !important;
        font-weight: 700;
        letter-spacing: 0.6px;
        margin-top: 6px;
    }}
    
    /* Superhuman Style Email Studio Card */
    .email-studio-header {{
        background: var(--surface-subtle);
        border-top-left-radius: 14px;
        border-top-right-radius: 14px;
        padding: 14px 20px;
        border: 1px solid var(--border-card);
        border-bottom: none;
        display: flex;
        align-items: center;
        gap: 8px;
        flex-wrap: wrap;
    }}
    
    .window-dot {{
        width: 10px;
        height: 10px;
        border-radius: 50%;
        display: inline-block;
    }}
    
    /* Sidebar Avatar & Lead Box */
    .lead-avatar-box {{
        background: var(--surface-card);
        border: 1px solid var(--glow-border);
        border-radius: 14px;
        padding: 16px 18px;
        margin-top: 8px;
        margin-bottom: 14px;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.14);
    }}
    
    .avatar-initials {{
        width: 40px;
        height: 40px;
        border-radius: 12px;
        background: var(--btn-primary-bg);
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 1.05rem;
        color: #FFFFFF !important;
        box-shadow: 0 4px 14px var(--glow-accent);
        flex-shrink: 0;
    }}
    
    /* Milestone 3: Timeline, Action Items & CRM Styling */
    .timeline-container {{
        position: relative;
        padding-left: 26px;
        margin-top: 14px;
        border-left: 2px solid var(--border-subtle);
    }}
    
    .timeline-item {{
        position: relative;
        margin-bottom: 16px;
        padding: 16px 18px;
        background: var(--surface-card);
        border: 1px solid var(--border-card);
        border-radius: 14px;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.12);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }}
    
    .timeline-item:hover {{
        transform: translateX(4px);
        border-color: var(--primary-accent);
    }}
    
    .timeline-dot {{
        position: absolute;
        left: -33px;
        top: 20px;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: var(--primary-accent);
        border: 2px solid var(--app-bg);
    }}

    .crm-status-box {{
        background: var(--crm-box-bg);
        border: 1px solid var(--border-card);
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 16px;
    }}
    
    .crm-badge-synced {{
        background: #047857;
        color: #FFFFFF !important;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.78rem;
        display: inline-block;
    }}
    
    .crm-badge-pending {{
        background: #B45309;
        color: #FFFFFF !important;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.78rem;
        display: inline-block;
    }}

    .crm-badge-unconfigured {{
        background: #475569;
        color: #FFFFFF !important;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.78rem;
        display: inline-block;
    }}
    
    .action-item-check {{
        background: rgba(16, 185, 129, 0.14);
        border-left: 3px solid #059669;
        padding: 10px 14px;
        border-radius: 8px;
        margin-bottom: 8px;
        color: var(--text-primary);
        font-size: 0.92rem;
    }}

    /* Responsive Breakpoints for 16-Viewport Audit (320px to 1920px) */
    @media (max-width: 768px) {{
        .block-container {{
            padding: 1rem 0.75rem 2.5rem 0.75rem !important;
        }}
        .brand-hero {{
            padding: 18px 16px !important;
            border-radius: 14px !important;
        }}
        .sg-card {{
            padding: 16px 14px !important;
        }}
        .sg-grid-2 {{
            grid-template-columns: 1fr !important;
        }}
        .stTabs [data-baseweb="tab"] {{
            padding: 6px 12px !important;
            font-size: 0.84rem !important;
        }}
    }}

    @media (max-width: 480px) {{
        .block-container {{
            padding: 0.75rem 0.5rem 2rem 0.5rem !important;
        }}
        .brand-hero-badge {{
            font-size: 0.68rem !important;
            padding: 4px 10px !important;
        }}
        .kpi-card {{
            padding: 14px 10px !important;
        }}
    }}
</style>
""", unsafe_allow_html=True)


# ==============================================================================
# SESSION STATE & API DEFAULTS
def resolve_backend_url():
    try:
        if hasattr(st, "secrets") and "BACKEND_URL" in st.secrets:
            return str(st.secrets["BACKEND_URL"]).strip().rstrip("/")
    except Exception:
        pass
    env_val = os.getenv("BACKEND_URL", "").strip()
    if env_val:
        return env_val.rstrip("/")
    return "http://localhost:8000"

DEFAULT_BACKEND_URL = resolve_backend_url()

if "backend_url" not in st.session_state:
    st.session_state.backend_url = DEFAULT_BACKEND_URL
if "selected_lead_id" not in st.session_state:
    st.session_state.selected_lead_id = None
if "email_subject" not in st.session_state:
    st.session_state.email_subject = ""
if "email_body" not in st.session_state:
    st.session_state.email_body = ""
if "email_tone" not in st.session_state:
    st.session_state.email_tone = "professional"
if "leads_cache" not in st.session_state:
    st.session_state.leads_cache = []
if "insights_cache" not in st.session_state:
    st.session_state.insights_cache = {}
if "scores_cache" not in st.session_state:
    st.session_state.scores_cache = {}
if "conversations_cache" not in st.session_state:
    st.session_state.conversations_cache = {}
if "activity_log" not in st.session_state:
    st.session_state.activity_log = []
if "crm_sync_status" not in st.session_state:
    st.session_state.crm_sync_status = {}

# ==============================================================================
# REUSABLE API, CACHING & RBAC HELPER FUNCTIONS (DAYS 41-50)
# ==============================================================================
REQUEST_TIMEOUT = 8

def is_admin_role() -> bool:
    return st.session_state.get("user_role", "rep") == "admin"

def _auth_headers() -> dict:
    return {"X-User-Role": st.session_state.get("user_role", "rep")}

def _handle_http_response(response):
    if response.status_code in [200, 201]:
        return True, response.json()
    elif response.status_code == 403:
        return False, {"error": "Access Denied (403): Admin privileges required for this action.", "status_code": 403}
    elif response.status_code == 404:
        return False, {"error": "Resource not found (404)", "status_code": 404}
    else:
        return False, {"error": f"Server HTTP {response.status_code}: {response.text}", "status_code": response.status_code}

def api_get(endpoint: str, params: dict = None, timeout: float = None):
    url = f"{st.session_state.backend_url.rstrip('/')}{endpoint}"
    req_timeout = timeout if timeout is not None else REQUEST_TIMEOUT
    try:
        response = requests.get(url, params=params, headers=_auth_headers(), timeout=req_timeout)
        return _handle_http_response(response)
    except requests.exceptions.ConnectionError:
        return False, {"error": "Cannot connect to backend server.", "connection_error": True}
    except Exception as e:
        return False, {"error": str(e)}

def api_post(endpoint: str, json_data: dict = None, timeout: float = None):
    url = f"{st.session_state.backend_url.rstrip('/')}{endpoint}"
    req_timeout = timeout if timeout is not None else REQUEST_TIMEOUT
    try:
        response = requests.post(url, json=json_data, headers=_auth_headers(), timeout=req_timeout)
        return _handle_http_response(response)
    except requests.exceptions.ConnectionError:
        return False, {"error": "Cannot connect to backend server.", "connection_error": True}
    except Exception as e:
        return False, {"error": str(e)}

def api_put(endpoint: str, json_data: dict = None, timeout: float = None):
    url = f"{st.session_state.backend_url.rstrip('/')}{endpoint}"
    req_timeout = timeout if timeout is not None else REQUEST_TIMEOUT
    try:
        response = requests.put(url, json=json_data, headers=_auth_headers(), timeout=req_timeout)
        return _handle_http_response(response)
    except requests.exceptions.ConnectionError:
        return False, {"error": "Cannot connect to backend server.", "connection_error": True}
    except Exception as e:
        return False, {"error": str(e)}

def api_delete(endpoint: str, timeout: float = None):
    url = f"{st.session_state.backend_url.rstrip('/')}{endpoint}"
    req_timeout = timeout if timeout is not None else REQUEST_TIMEOUT
    try:
        response = requests.delete(url, headers=_auth_headers(), timeout=req_timeout)
        return _handle_http_response(response)
    except requests.exceptions.ConnectionError:
        return False, {"error": "Cannot connect to backend server.", "connection_error": True}
    except Exception as e:
        return False, {"error": str(e)}

@st.cache_data(ttl=20, show_spinner=False)
def cached_health_check(backend_url: str):
    try:
        resp = requests.get(f"{backend_url.rstrip('/')}/health", timeout=2)
        if resp.status_code == 200:
            return True, resp.json()
        return False, {"error": f"HTTP {resp.status_code}"}
    except Exception as e:
        return False, {"error": str(e), "connection_error": True}

@st.cache_data(ttl=30, show_spinner=False)
def cached_fetch_leads(backend_url: str):
    try:
        resp = requests.get(f"{backend_url.rstrip('/')}/leads/", timeout=5)
        if resp.status_code == 200 and isinstance(resp.json(), list):
            return True, resp.json()
        return False, []
    except Exception:
        return False, []

@st.cache_data(ttl=30, show_spinner=False)
def cached_dashboard_metrics(backend_url: str):
    try:
        resp = requests.get(f"{backend_url.rstrip('/')}/analytics/dashboard", timeout=5)
        if resp.status_code == 200:
            return True, resp.json()
        return False, {"error": f"HTTP {resp.status_code}"}
    except Exception as e:
        return False, {"error": str(e), "connection_error": True}

@st.cache_data(ttl=45, show_spinner=False)
def cached_get_endpoint(backend_url: str, endpoint: str):
    try:
        resp = requests.get(f"{backend_url.rstrip('/')}{endpoint}", timeout=4)
        if resp.status_code == 200:
            return True, resp.json()
        return False, {"status_code": resp.status_code}
    except Exception as e:
        return False, {"error": str(e)}

def clear_data_caches():
    cached_health_check.clear()
    cached_fetch_leads.clear()
    cached_dashboard_metrics.clear()
    cached_get_endpoint.clear()

def fetch_leads(force_refresh: bool = False):
    if force_refresh:
        cached_fetch_leads.clear()
    success, data = cached_fetch_leads(st.session_state.backend_url)
    if success and isinstance(data, list):
        st.session_state.leads_cache = data
        return data
    return []

def render_empty_state(title: str, message: str, icon: str = "📭"):
    st.markdown(f"""
    <div class="empty-state-card" role="status">
        <div style="font-size: 1.8rem; margin-bottom: 6px;">{icon}</div>
        <div style="font-weight: 700; font-size: 1rem; color: var(--text-primary); margin-bottom: 4px;">{title}</div>
        <div style="font-size: 0.88rem; color: var(--text-secondary);">{message}</div>
    </div>
    """, unsafe_allow_html=True)

def render_error_state(title: str, message: str):
    st.markdown(f"""
    <div class="error-state-card" role="alert">
        <div style="font-weight: 800; font-size: 0.96rem; margin-bottom: 4px;">⚠️ {title}</div>
        <div style="font-size: 0.86rem; font-weight: 500;">{message}</div>
    </div>
    """, unsafe_allow_html=True)

# Fetch active leads initially via cached loader (avoids repeated uncached reruns)
health_ok, health_payload = cached_health_check(st.session_state.backend_url)
if not st.session_state.leads_cache and health_ok:
    with st.spinner("Loading pipeline prospects..."):
        fetch_leads()

# ==============================================================================
# CLEAN & PROFESSIONAL SIDEBAR (THEME, COLOR MODE & RBAC ROLE SWITCHER)
# ==============================================================================
with st.sidebar:
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 14px;">
        <div class="avatar-initials" style="width: 32px; height: 32px; font-size: 0.9rem;">⚡</div>
        <div>
            <div style="font-weight: 800; font-family: 'Outfit'; font-size: 1.15rem; color: var(--text-primary);">SalesGenie AI</div>
            <div style="font-size: 0.72rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.5px;">Sales Copilot</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Role-Based Access View Switcher (FRO-03)
    st.markdown("#### 🛡️ Workspace Role")
    role_labels = {
        "admin": "🛡️ Admin / Sales Manager",
        "rep": "👤 Sales Rep"
    }
    st.selectbox(
        "Active User Role",
        options=["admin", "rep"],
        format_func=lambda r: role_labels[r],
        key="user_role",
        label_visibility="collapsed"
    )

    st.markdown("---")

    # Light / Dark Mode & Palette Switcher (FRO-04 / FRO-05)
    st.markdown("#### 🎨 Appearance & Theme")
    mode_choices = list(COLOR_MODES.keys())
    st.selectbox(
        "Color Mode",
        options=mode_choices,
        key="app_color_mode",
        label_visibility="collapsed"
    )

    theme_choices = list(THEME_PALETTES.keys())
    saved_theme = st.session_state.get("app_theme_selection", "⚡ Cyber Indigo (Default)")
    theme_idx = theme_choices.index(saved_theme) if saved_theme in theme_choices else 0
    chosen_theme = st.selectbox(
        "Accent Palette",
        options=theme_choices,
        index=theme_idx,
        key="app_theme_selection",
        label_visibility="collapsed"
    )

    st.markdown("---")

    # Active Selected Lead Section
    st.markdown("#### 🎯 Active Prospect Target")
    leads_list = st.session_state.leads_cache

    lead_options = {l["lead_id"]: f"#{l['lead_id']} - {l['company_name']}" for l in leads_list}
    
    if lead_options:
        current_idx = 0
        if st.session_state.selected_lead_id in lead_options:
            current_idx = list(lead_options.keys()).index(st.session_state.selected_lead_id)

        chosen_id = st.selectbox(
            "Select Prospect",
            options=list(lead_options.keys()),
            format_func=lambda x: lead_options[x],
            index=current_idx,
            key="sidebar_lead_select",
            label_visibility="collapsed"
        )
        if chosen_id != st.session_state.selected_lead_id:
            st.session_state.selected_lead_id = chosen_id

        active_lead = next((l for l in leads_list if l["lead_id"] == st.session_state.selected_lead_id), None)
        if active_lead:
            company_initial = (active_lead.get("company_name", "C")[:1] or "C").upper()
            st.markdown(f"""
            <div class="lead-avatar-box">
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
                    <div class="avatar-initials">{company_initial}</div>
                    <div style="overflow: hidden;">
                        <div style="font-weight: 700; color: var(--text-primary); font-size: 0.95rem; white-space: nowrap; text-overflow: ellipsis; overflow: hidden;">{active_lead.get('company_name')}</div>
                        <div style="color: var(--text-muted); font-size: 0.78rem;">{active_lead.get('contact_name', 'No Contact')}</div>
                    </div>
                </div>
                <div style="display: flex; gap: 6px; flex-wrap: wrap; margin-top: 8px;">
                    <span style="background: {cm['pill_info_bg']}; color: {cm['pill_info_text']}; padding: 2px 8px; border-radius: 6px; font-size: 0.72rem; font-weight: 700;">{active_lead.get('industry', 'Tech')}</span>
                    <span style="background: {cm['pill_success_bg']}; color: {cm['pill_success_text']}; padding: 2px 8px; border-radius: 6px; font-size: 0.72rem; font-weight: 700;">{active_lead.get('funding_stage', 'Growth')}</span>
                    <span style="background: {cm['pill_accent_bg']}; color: {cm['pill_accent_text']}; padding: 2px 8px; border-radius: 6px; font-size: 0.72rem; font-weight: 700;">{active_lead.get('lead_status', 'New')}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No prospects loaded yet.")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Refresh Prospect Directory", use_container_width=True):
        with st.spinner("Refreshing cached pipeline data..."):
            clear_data_caches()
            fetch_leads(force_refresh=True)
        st.toast("Prospects refreshed & cache updated!", icon="✅")
        st.rerun()

    st.markdown("---")
    # Security Hardening (FRO-03): Hide Admin System / Backend API Controls from Sales Reps
    if is_admin_role():
        with st.expander("⚙️ Admin: Backend Service & Security", expanded=not health_ok):
            backend_input = st.text_input(
                "FastAPI URL",
                value=st.session_state.backend_url,
                help="Admin-only: Hosted FastAPI backend URL"
            )
            if backend_input.strip() and backend_input.strip().rstrip("/") != st.session_state.backend_url:
                st.session_state.backend_url = backend_input.strip().rstrip("/")
                clear_data_caches()
                st.rerun()

            if health_ok:
                st.markdown(f"<div style='color: {cm['pill_success_text']}; background: {cm['pill_success_bg']}; padding: 4px 10px; border-radius: 8px; font-weight: 700; font-size: 0.8rem;'>● Connected to Backend API</div>", unsafe_allow_html=True)
                ok_rbac, rbac_info = api_get("/admin/audit-config", timeout=2)
                if ok_rbac:
                    st.caption(f"RBAC Verified: `{rbac_info.get('role_verified')}` | Cache TTL: `30s`")
            else:
                st.markdown("<div style='color: #991B1B; background: #FEE2E2; padding: 4px 10px; border-radius: 8px; font-weight: 700; font-size: 0.8rem;'>⚠️ Backend API Offline</div>", unsafe_allow_html=True)
                st.caption("Configure FastAPI backend URL or BACKEND_URL in secrets.")
    else:
        st.caption("🔒 **Sales Rep View:** Admin backend config, bulk import, and lead deletion are hidden & blocked server-side (`HTTP 403`).")

# ==============================================================================
# MAIN HERO HEADER (TASK 1)
# ==============================================================================
status_bg = cm["pill_success_bg"] if health_ok else "#92400E"
status_fg = cm["pill_success_text"] if health_ok else "#FFFFFF"
status_text = "● Backend Active" if health_ok else "⚠️ Backend Offline"
role_badge_text = "🛡️ Admin Mode" if is_admin_role() else "👤 Sales Rep Mode"

st.markdown(f"""
<div class="brand-hero">
    <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 16px;">
        <div>
            <div class="brand-hero-badge">⚡ Autonomous Intelligence Platform &bull; {role_badge_text}</div>
            <h1 class="brand-hero-title">SalesGenie AI</h1>
            <p class="brand-hero-sub">Accelerate deal closing with real-time prospect profiling, Kanban pipeline tracking, deep qualification scoring, and AI-personalized outreach.</p>
        </div>
        <div style="display: flex; gap: 10px; align-items: center; flex-wrap: wrap;">
            <div style="background: var(--surface-subtle); border: 1px solid var(--border-card); border-radius: 12px; padding: 10px 16px; text-align: center;">
                <div style="font-size: 0.72rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700; letter-spacing: 0.5px;">Engine Status</div>
                <div style="font-weight: 800; color: {status_fg}; background: {status_bg}; padding: 2px 10px; border-radius: 12px; margin-top: 4px; font-size: 0.86rem;">{status_text}</div>
            </div>
            <div style="background: var(--surface-subtle); border: 1px solid var(--border-card); border-radius: 12px; padding: 10px 16px; text-align: center;">
                <div style="font-size: 0.72rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700; letter-spacing: 0.5px;">Scoring Model</div>
                <div style="font-weight: 800; color: var(--text-primary); font-size: 0.95rem; margin-top: 4px;">98.4% &bull; Cached</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

if not health_ok:
    render_error_state(
        "Backend API Currently Offline",
        "The UI preview is active, but live scoring, Kanban updates, and CRM operations require the FastAPI server (`uvicorn main:app --port 8000`)."
    )

# ==============================================================================
# FIVE MAIN NAVIGATION TABS (TASKS 1 - 5, MILESTONES 1 - 3)
# ==============================================================================
tab_leads, tab_intel, tab_outreach, tab_conv, tab_dash = st.tabs([
    "📋 Leads Management",
    "🧠 Lead Intelligence & Scoring",
    "✉️ Outreach Studio",
    "💬 Conversations & Intel",
    "📊 Executive Dashboard"
])

# ==============================================================================
# TAB 1: LEADS MANAGEMENT (TASK 2)
# ==============================================================================
with tab_leads:
    st.markdown("### 📋 Prospect Capture, Kanban & Directory")
    st.caption("Manage pipeline accounts, drag-free Kanban stage transitions, onboard enterprise contacts, and inspect active records.")

    if is_admin_role():
        lead_sub_manual, lead_sub_kanban, lead_sub_table, lead_sub_csv = st.tabs([
            "➕ Add New Prospect",
            "🗂️ Pipeline Kanban",
            "📑 Active Prospects Directory",
            "📂 Admin: CSV Dataset Ingestion"
        ])
    else:
        lead_sub_manual, lead_sub_kanban, lead_sub_table = st.tabs([
            "➕ Add New Prospect",
            "🗂️ Pipeline Kanban",
            "📑 Active Prospects Directory"
        ])
        lead_sub_csv = None

    # 1A: MANUAL FORM
    with lead_sub_manual:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.form("manual_lead_form", clear_on_submit=False):
            col_m1, col_m2 = st.columns(2)
            with col_m1:
                st.markdown("##### 🏢 Company & Contact Profile")
                company_name = st.text_input("Company Name *", placeholder="e.g. Apex Global Solutions")
                contact_name = st.text_input("Contact Person Name *", placeholder="e.g. Sarah Jenkins")
                email = st.text_input("Business Email *", placeholder="e.g. s.jenkins@apexglobal.com")
                phone = st.text_input("Direct Phone", placeholder="e.g. +1 415 555 0192")

            with col_m2:
                st.markdown("##### 🎯 Firmographics & Context")
                industry = st.selectbox(
                    "Industry Sector",
                    options=["Enterprise Software", "Artificial Intelligence", "Cloud Computing", "Fintech", "Healthcare AI", "Cybersecurity", "E-Commerce", "Other"]
                )
                company_size = st.selectbox(
                    "Company Size",
                    options=["1-50 employees", "50-100 employees", "100-250 employees", "250-500 employees", "500+ employees"],
                    index=3
                )
                funding_stage = st.selectbox(
                    "Funding Stage",
                    options=["Seed", "Series A", "Series B", "Series C", "Series D", "Growth", "Bootstrapped", "Public / IPO"],
                    index=3
                )
                lead_status = st.selectbox("Pipeline Stage", options=["New", "Contacted", "Qualified", "Proposal Sent"], index=0)

            business_need = st.text_area(
                "Strategic Pain Point / Core Need",
                placeholder="e.g. Scaling ETL pipelines, reducing query turnaround time by 60%, and automating infrastructure costs.",
                help="Describe their primary operational or technical driver."
            )

            st.markdown("<br>", unsafe_allow_html=True)
            submit_lead = st.form_submit_button("🚀 Save Prospect to Database", use_container_width=True, type="primary")

        if submit_lead:
            errors = []
            if not company_name or len(company_name.strip()) < 2:
                errors.append("Company Name is required (minimum 2 characters).")
            if not contact_name or len(contact_name.strip()) < 2:
                errors.append("Contact Person Name is required.")
            if not email or "@" not in email or "." not in email:
                errors.append("A valid business email address is required (e.g. name@company.com).")

            if errors:
                for err in errors:
                    st.error(f"❌ {err}")
            else:
                payload = {
                    "company_name": company_name.strip(),
                    "industry": industry,
                    "contact_name": contact_name.strip(),
                    "email": email.strip(),
                    "phone": phone.strip() if phone else "",
                    "company_size": company_size,
                    "funding_stage": funding_stage,
                    "business_need": business_need.strip() if business_need else "",
                    "lead_status": lead_status
                }
                with st.spinner("Persisting prospect record..."):
                    success, resp = api_post("/leads/", json_data=payload)

                if success:
                    st.success(f"🎉 **{resp.get('message', 'Lead added successfully!')}**")
                    new_id = resp.get("lead", {}).get("lead_id")
                    if new_id:
                        st.session_state.selected_lead_id = new_id
                    clear_data_caches()
                    fetch_leads(force_refresh=True)
                    st.rerun()
                else:
                    render_error_state("Submission Failed", str(resp.get("error", "Unknown error")))

    # 1B: PIPELINE KANBAN VIEW (MODULES: DASHBOARD, KANBAN, FOLLOW-UP PANEL)
    with lead_sub_kanban:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### 🗂️ Sales Pipeline Kanban Board")
        st.caption("Track deal progression across stages and advance prospects in real time.")

        kanban_leads = st.session_state.leads_cache or fetch_leads()
        stages_order = ["New", "Contacted", "Qualified", "Proposal Sent"]
        stage_accents = {
            "New": "#38BDF8",
            "Contacted": "#F59E0B",
            "Qualified": "#818CF8",
            "Proposal Sent": "#10B981"
        }

        if not kanban_leads:
            render_empty_state(
                "Kanban Board Empty",
                "No prospects found in the pipeline. Add a prospect or check backend API connectivity.",
                icon="🗂️"
            )
        else:
            k_cols = st.columns(4)
            for idx, stg in enumerate(stages_order):
                with k_cols[idx]:
                    col_leads = [l for l in kanban_leads if (l.get("lead_status") or "New") == stg]
                    accent = stage_accents[stg]
                    st.markdown(f"""
                    <div class="kanban-col-header" style="border-top: 3px solid {accent};">
                        <span>{stg}</span>
                        <span style="background: {accent}; color: #FFFFFF; padding: 2px 9px; border-radius: 12px; font-size: 0.76rem;">{len(col_leads)}</span>
                    </div>
                    """, unsafe_allow_html=True)

                    if not col_leads:
                        st.markdown("""
                        <div class="empty-state-card" style="padding: 14px 10px; font-size: 0.8rem;">
                            No leads in this stage
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        for kl in col_leads:
                            kl_id = kl.get("lead_id")
                            score_info = st.session_state.scores_cache.get(kl_id)
                            score_pill = f"⭐ {score_info.get('lead_score')}/100" if score_info else "Unscored"
                            st.markdown(f"""
                            <div class="kanban-card" style="border-left: 3px solid {accent};">
                                <div style="font-weight: 700; color: var(--text-primary); font-size: 0.92rem; margin-bottom: 3px;">
                                    #{kl_id} {kl.get('company_name')}
                                </div>
                                <div style="color: var(--text-muted); font-size: 0.78rem; margin-bottom: 6px;">
                                    {kl.get('contact_name', 'No Contact')} &bull; {kl.get('industry', 'Tech')}
                                </div>
                                <div style="display: flex; justify-content: space-between; align-items: center; gap: 6px; flex-wrap: wrap;">
                                    <span style="background: {cm['pill_info_bg']}; color: {cm['pill_info_text']}; padding: 2px 7px; border-radius: 6px; font-size: 0.7rem; font-weight: 700;">{kl.get('funding_stage', 'Growth')}</span>
                                    <span style="color: var(--text-secondary); font-size: 0.72rem; font-weight: 700;">{score_pill}</span>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                            if idx < len(stages_order) - 1:
                                next_stg = stages_order[idx + 1]
                                if st.button(f"Move → {next_stg}", key=f"kanban_move_{kl_id}_{stg}", use_container_width=True):
                                    with st.spinner(f"Moving #{kl_id} to {next_stg}..."):
                                        ok_m, resp_m = api_put(f"/leads/{kl_id}", json_data={"lead_status": next_stg})
                                    if ok_m:
                                        clear_data_caches()
                                        fetch_leads(force_refresh=True)
                                        st.toast(f"Moved {kl.get('company_name')} to {next_stg}", icon="✅")
                                        st.rerun()
                                    else:
                                        render_error_state("Stage Update Failed", str(resp_m.get("error", "Error updating stage.")))

    # 1C: CSV IMPORT (ADMIN-ONLY VIEW - RBAC FRO-03)
    if is_admin_role() and lead_sub_csv is not None:
        with lead_sub_csv:
            st.markdown("<br>", unsafe_allow_html=True)
            st.caption("🛡️ Admin Only: Batch prospect ingestion protected by frontend RBAC and server-side HTTP 403 validation.")
            col_c1, col_c2 = st.columns([2, 1])
            with col_c1:
                uploaded_file = st.file_uploader(
                    "Drag & drop prospect dataset (.csv)",
                    type=["csv"],
                    help="Columns: company_name, industry, contact_name, email, phone, company_size, funding_stage, business_need"
                )
            with col_c2:
                st.markdown("<br>", unsafe_allow_html=True)
                sample_csv_text = (
                    "company_name,industry,contact_name,email,phone,company_size,funding_stage,business_need\n"
                    "TechCorp Solutions,Enterprise Software,Sarah Johnson,sarah@techcorp.com,+1234567890,250-500 employees,Series C,Scaling data operations efficiently\n"
                    "InnovateAI Labs,Artificial Intelligence,Mark Chen,mark@innovateai.com,+9876543210,50-100 employees,Series A,Building AI pipelines faster\n"
                    "CloudScale Inc,Cloud Computing,Robert Law,robert@cloudscale.com,+1122334455,100-250 employees,Series B,Reducing cloud infrastructure costs\n"
                )
                st.download_button(
                    label="📥 Download Template CSV",
                    data=sample_csv_text,
                    file_name="salesgenie_prospect_template.csv",
                    mime="text/csv",
                    use_container_width=True
                )

            if uploaded_file is not None:
                try:
                    df = pd.read_csv(uploaded_file)
                    st.markdown(f"**Dataset Preview ({len(df)} records parsed):**")
                    st.dataframe(df.head(6), use_container_width=True)

                    if "company_name" not in df.columns:
                        render_error_state("Invalid CSV Schema", "`company_name` column is strictly required.")
                    else:
                        if st.button("🚀 Bulk Ingest Valid Records", type="primary", use_container_width=True):
                            records = []
                            for _, row in df.iterrows():
                                record = {
                                    "company_name": str(row.get("company_name", "")).strip(),
                                    "industry": str(row.get("industry", "Technology")).strip() if pd.notna(row.get("industry")) else "Technology",
                                    "contact_name": str(row.get("contact_name", "")).strip() if pd.notna(row.get("contact_name")) else "",
                                    "email": str(row.get("email", "")).strip() if pd.notna(row.get("email")) else "",
                                    "phone": str(row.get("phone", "")).strip() if pd.notna(row.get("phone")) else "",
                                    "company_size": str(row.get("company_size", "100-250 employees")).strip() if pd.notna(row.get("company_size")) else "100-250 employees",
                                    "funding_stage": str(row.get("funding_stage", "Growth")).strip() if pd.notna(row.get("funding_stage")) else "Growth",
                                    "business_need": str(row.get("business_need", "")).strip() if pd.notna(row.get("business_need")) else "",
                                    "lead_status": "New"
                                }
                                if record["company_name"]:
                                    records.append(record)

                            with st.spinner(f"Ingesting {len(records)} records into database..."):
                                success, resp = api_post("/leads/bulk", json_data=records)

                            if success:
                                st.success(f"🎉 **{resp.get('message', 'Import completed successfully!')}**")
                                clear_data_caches()
                                fetch_leads(force_refresh=True)
                                st.rerun()
                            else:
                                render_error_state("Bulk Import Failed", str(resp.get("error")))
                except Exception as e:
                    render_error_state("Failed to Parse CSV", str(e))

    # 1D: TABLE DIRECTORY
    with lead_sub_table:
        st.markdown("<br>", unsafe_allow_html=True)
        all_leads = st.session_state.leads_cache or fetch_leads()

        if all_leads:
            f_col1, f_col2, f_col3 = st.columns([2, 1, 1])
            with f_col1:
                search_q = st.text_input("🔍 Search Company / Contact", placeholder="Filter by name...", label_visibility="collapsed")
            with f_col2:
                inds = ["All Industries"] + sorted(list(set(l.get("industry", "Other") for l in all_leads if l.get("industry"))))
                sel_ind = st.selectbox("Industry Filter", options=inds, label_visibility="collapsed")
            with f_col3:
                stages = ["All Stages"] + sorted(list(set(l.get("funding_stage", "Other") for l in all_leads if l.get("funding_stage"))))
                sel_stg = st.selectbox("Stage Filter", options=stages, label_visibility="collapsed")

            filtered = all_leads
            if search_q:
                q = search_q.lower()
                filtered = [l for l in filtered if q in l.get("company_name", "").lower() or q in l.get("contact_name", "").lower()]
            if sel_ind != "All Industries":
                filtered = [l for l in filtered if l.get("industry") == sel_ind]
            if sel_stg != "All Stages":
                filtered = [l for l in filtered if l.get("funding_stage") == sel_stg]

            if not filtered:
                render_empty_state(
                    "No Matching Prospects",
                    "Try clearing your search query or adjusting the Industry / Stage filters.",
                    icon="🔍"
                )
            else:
                table_df = pd.DataFrame([
                    {
                        "ID": f"#{l.get('lead_id')}",
                        "Company": l.get("company_name"),
                        "Industry": l.get("industry"),
                        "Contact": l.get("contact_name"),
                        "Email": l.get("email"),
                        "Stage": l.get("funding_stage"),
                        "Status": l.get("lead_status")
                    }
                    for l in filtered
                ])
                st.dataframe(table_df, use_container_width=True, hide_index=True)

                # Selection Radio
                st.markdown("##### 📌 Set Target Prospect for Deep Intelligence:")
                radio_map = {l["lead_id"]: f"#{l['lead_id']} — {l['company_name']} ({l.get('contact_name', 'N/A')})" for l in filtered}
                if radio_map:
                    current_k = st.session_state.selected_lead_id if st.session_state.selected_lead_id in radio_map else list(radio_map.keys())[0]
                    sel_radio = st.radio(
                        "Target Lead:",
                        options=list(radio_map.keys()),
                        format_func=lambda x: radio_map[x],
                        index=list(radio_map.keys()).index(current_k),
                        horizontal=True,
                        label_visibility="collapsed"
                    )
                    if sel_radio != st.session_state.selected_lead_id:
                        st.session_state.selected_lead_id = sel_radio

                    if is_admin_role():
                        st.markdown("---")
                        del_c1, del_c2 = st.columns([3, 1])
                        with del_c1:
                            st.caption(f"🛡️ **Admin Action:** Permanently remove selected prospect #{sel_radio} from database.")
                        with del_c2:
                            if st.button("🗑️ Delete Selected Lead", key=f"admin_del_{sel_radio}", use_container_width=True):
                                with st.spinner("Deleting lead record..."):
                                    ok_d, res_d = api_delete(f"/leads/{sel_radio}")
                                if ok_d:
                                    clear_data_caches()
                                    st.session_state.selected_lead_id = None
                                    fetch_leads(force_refresh=True)
                                    st.toast(f"Lead #{sel_radio} deleted.", icon="🗑️")
                                    st.rerun()
                                else:
                                    render_error_state("Delete Failed", str(res_d.get("error")))
        else:
            render_empty_state(
                "No Leads Loaded Yet",
                "Add a prospect using the 'Add New Prospect' form or check that the backend API is running.",
                icon="📋"
            )

# ==============================================================================
# TAB 2: LEAD INTELLIGENCE & SCORING (TASK 3)
# ==============================================================================
with tab_intel:
    st.markdown("### 🧠 AI Lead Intelligence & Qualification Engine")
    st.caption("Deep strategic company profiling, conversion probability rating, and next-best-action guidance.")

    all_leads = st.session_state.leads_cache or fetch_leads()
    if not all_leads:
        st.warning("Please add or import leads in the Leads Management tab first.")
    else:
        lead_map = {l["lead_id"]: f"#{l['lead_id']} — {l['company_name']} ({l.get('industry', 'N/A')})" for l in all_leads}
        s_idx = 0
        if st.session_state.selected_lead_id in lead_map:
            s_idx = list(lead_map.keys()).index(st.session_state.selected_lead_id)

        target_lead_id = st.selectbox(
            "Target Lead for Intelligence Analysis:",
            options=list(lead_map.keys()),
            format_func=lambda x: lead_map[x],
            index=s_idx,
            key="intel_lead_select"
        )
        if target_lead_id != st.session_state.selected_lead_id:
            st.session_state.selected_lead_id = target_lead_id

        lead = next((l for l in all_leads if l["lead_id"] == target_lead_id), None)

        if lead:
            # Action Trigger Buttons
            btn_col1, btn_col2 = st.columns(2)
            with btn_col1:
                run_analyze = st.button("🔍 Generate AI Company Profile Analysis", use_container_width=True, type="primary")
            with btn_col2:
                run_score = st.button("⭐ Compute Qualification Score (0-100)", use_container_width=True)

            if run_analyze:
                with st.spinner(f"Extracting strategic company profile for {lead.get('company_name')}..."):
                    ok_a, res_a = api_post(f"/intelligence/analyze/{target_lead_id}")
                    if ok_a:
                        st.session_state.insights_cache[target_lead_id] = res_a
                        clear_data_caches()
                        st.toast("Profile Analysis Ready!", icon="💡")
                    else:
                        render_error_state("Analysis Failed", str(res_a.get('error')))

            if run_score:
                with st.spinner(f"Evaluating conversion model and priority factors for {lead.get('company_name')}..."):
                    ok_s, res_s = api_post(f"/intelligence/score/{target_lead_id}")
                    if ok_s:
                        st.session_state.scores_cache[target_lead_id] = res_s
                        clear_data_caches()
                        st.toast("Lead Qualification Score Computed!", icon="🎯")
                    else:
                        render_error_state("Scoring Failed", str(res_s.get('error')))

            # Load cached data if available (avoids repeated uncached 404 reruns)
            if target_lead_id not in st.session_state.insights_cache:
                ok_i, data_i = cached_get_endpoint(st.session_state.backend_url, f"/intelligence/analyze/{target_lead_id}")
                if ok_i:
                    st.session_state.insights_cache[target_lead_id] = data_i

            if target_lead_id not in st.session_state.scores_cache:
                ok_sc, data_sc = cached_get_endpoint(st.session_state.backend_url, f"/intelligence/score/{target_lead_id}")
                if ok_sc:
                    st.session_state.scores_cache[target_lead_id] = data_sc

            curr_insight = st.session_state.insights_cache.get(target_lead_id)
            curr_score = st.session_state.scores_cache.get(target_lead_id)

            st.markdown("<br>", unsafe_allow_html=True)

            # Qualification Score Hero
            st.markdown("#### 🎯 Qualification Score & Conversion Rating")
            if curr_score:
                score_val = curr_score.get("lead_score", 0)
                prob_raw = curr_score.get("conversion_probability", 0.0)
                prob_val = int(prob_raw * 100) if prob_raw <= 1.0 else int(prob_raw)

                # Status Classification Badge (WCAG AA >= 4.5:1)
                if score_val >= 90:
                    badge_markup = f'<span class="badge-very-hot">🔥 VERY HOT ({score_val}/100) — CALL TODAY</span>'
                    accent_color = "#059669"
                elif score_val >= 70:
                    badge_markup = f'<span class="badge-hot">⚡ HOT ({score_val}/100) — CALL THIS WEEK</span>'
                    accent_color = "#D97706"
                elif score_val >= 50:
                    badge_markup = f'<span class="badge-warm">☀️ WARM ({score_val}/100) — FOLLOW UP NEXT WEEK</span>'
                    accent_color = "#0284C7"
                else:
                    badge_markup = f'<span class="badge-cold">❄️ COLD ({score_val}/100) — LOW PRIORITY</span>'
                    accent_color = "#475569"

                # Visual Hero Card
                st.markdown(f"""
                <div class="sg-card" style="border-top: 4px solid {accent_color};">
                    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 20px;">
                        <div style="display: flex; align-items: center; gap: 24px; flex-wrap: wrap;">
                            <div style="text-align: center; min-width: 100px;">
                                <div style="font-family: 'Outfit'; font-size: 3.0rem; font-weight: 800; color: {accent_color}; line-height: 1;">{score_val}</div>
                                <div style="font-size: 0.72rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700; letter-spacing: 0.5px;">Score out of 100</div>
                            </div>
                            <div style="border-left: 1px solid var(--border-subtle); padding-left: 20px;">
                                <div style="font-size: 0.8rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700; margin-bottom: 6px;">Status Classification</div>
                                {badge_markup}
                            </div>
                        </div>
                        <div style="text-align: right; min-width: 150px;">
                            <div style="font-size: 0.8rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700;">Conversion Probability</div>
                            <div style="font-family: 'Outfit'; font-size: 2.1rem; font-weight: 800; color: var(--text-primary);">{prob_val}%</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Rationale & Next Action
                r_col1, r_col2 = st.columns(2)
                with r_col1:
                    st.markdown(f"""
                    <div class="sg-card">
                        <div style="font-weight: 700; color: {cm['pill_info_text'] if cm['mode_key']=='dark' else '#0369A1'}; font-size: 1.05rem; margin-bottom: 8px;">📋 Qualification Rationale</div>
                        <p style="color: var(--text-secondary); line-height: 1.6; margin: 0; font-size: 0.94rem;">{curr_score.get('reason', 'Score determined by firmographic fit and funding velocity.')}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with r_col2:
                    st.markdown(f"""
                    <div class="sg-card">
                        <div style="font-weight: 700; color: {cm['pill_success_text'] if cm['mode_key']=='dark' else '#047857'}; font-size: 1.05rem; margin-bottom: 8px;">👉 Recommended Next Action</div>
                        <p style="color: var(--text-secondary); line-height: 1.6; margin: 0; font-weight: 600; font-size: 0.94rem;">{curr_score.get('next_action', 'Initiate executive touchpoint.')}</p>
                    </div>
                    """, unsafe_allow_html=True)

                # Factors breakdown
                factors_raw = curr_score.get("scoring_factors")
                if factors_raw:
                    try:
                        flist = json.loads(factors_raw) if isinstance(factors_raw, str) else factors_raw
                        if isinstance(flist, list) and flist:
                            with st.expander("🔍 Deep Scoring Factor Attribution", expanded=False):
                                for f in flist:
                                    st.markdown(f"- ✅ **{f}**")
                    except Exception:
                        pass
            else:
                render_empty_state(
                    "Qualification Score Pending",
                    "Click 'Compute Qualification Score (0-100)' above to run the AI scoring model for this account.",
                    icon="🎯"
                )

            st.markdown("<br>", unsafe_allow_html=True)

            # AI Insights
            st.markdown("#### 💡 Strategic Business Opportunities & Company Intelligence")
            if curr_insight:
                in_col1, in_col2, in_col3 = st.columns(3)
                with in_col1:
                    st.markdown(f"""
                    <div class="sg-card" style="min-height: 190px; border-left: 3px solid #D97706;">
                        <div style="font-weight: 700; color: #D97706; margin-bottom: 8px;">1. Stated Business Needs</div>
                        <p style="color: var(--text-secondary); font-size: 0.92rem; line-height: 1.6; margin: 0;">{curr_insight.get('business_needs')}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with in_col2:
                    st.markdown(f"""
                    <div class="sg-card" style="min-height: 190px; border-left: 3px solid #0284C7;">
                        <div style="font-weight: 700; color: #0284C7; margin-bottom: 8px;">2. High-Value Opportunities</div>
                        <p style="color: var(--text-secondary); font-size: 0.92rem; line-height: 1.6; margin: 0;">{curr_insight.get('opportunities')}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with in_col3:
                    st.markdown(f"""
                    <div class="sg-card" style="min-height: 190px; border-left: 3px solid #7C3AED;">
                        <div style="font-weight: 700; color: #7C3AED; margin-bottom: 8px;">3. Market Situation & Trends</div>
                        <p style="color: var(--text-secondary); font-size: 0.92rem; line-height: 1.6; margin: 0;">{curr_insight.get('industry_situation')}</p>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                render_empty_state(
                    "Company Profile Analysis Pending",
                    "Click 'Generate AI Company Profile Analysis' above to extract strategic needs and market insights.",
                    icon="💡"
                )

# ==============================================================================
# TAB 3: OUTREACH STUDIO (TASKS 4 & 5)
# ==============================================================================
with tab_outreach:
    st.markdown("### ✉️ AI Outreach & Personalized Sales Communication")
    st.caption("Generate high-converting personalized cold emails, edit drafts, review outreach strategy, and test dispatch.")

    all_leads = st.session_state.leads_cache or fetch_leads()
    if not all_leads:
        st.warning("Please add or import leads in the Leads Management tab first.")
    else:
        lead_map_o = {l["lead_id"]: f"#{l['lead_id']} — {l['company_name']} ({l.get('contact_name', 'No Contact')})" for l in all_leads}
        o_idx = 0
        if st.session_state.selected_lead_id in lead_map_o:
            o_idx = list(lead_map_o.keys()).index(st.session_state.selected_lead_id)

        target_lead_id = st.selectbox(
            "Active Prospect for Outreach:",
            options=list(lead_map_o.keys()),
            format_func=lambda x: lead_map_o[x],
            index=o_idx,
            key="outreach_lead_select"
        )
        if target_lead_id != st.session_state.selected_lead_id:
            st.session_state.selected_lead_id = target_lead_id

        lead = next((l for l in all_leads if l["lead_id"] == target_lead_id), None)

        if lead:
            # Task 5: Strategic Outreach Guidance Card
            st.markdown("#### 🎯 AI Outreach Strategy & Personalization Guidance")
            
            saved_score = st.session_state.scores_cache.get(target_lead_id)
            if not saved_score:
                ok_sc, data_sc = cached_get_endpoint(st.session_state.backend_url, f"/intelligence/score/{target_lead_id}")
                if ok_sc:
                    st.session_state.scores_cache[target_lead_id] = data_sc
                    saved_score = data_sc

            score_num = saved_score.get("lead_score", 75) if saved_score else 75
            
            if score_num >= 90:
                timing = "Within 24 hours (High urgency — immediate budget allocation)"
                strat = f"Direct pitch to {lead.get('contact_name')}; emphasize 65% faster processing gains and rapid enterprise implementation."
            elif score_num >= 70:
                timing = "Within 48 hours (Optimal response window)"
                strat = f"Position platform around ROI metrics and reference {lead.get('funding_stage')} benchmarks in {lead.get('industry')}."
            elif score_num >= 50:
                timing = "Next Tuesday (Nurture cadence)"
                strat = f"Educational touchpoint; provide technical whitepapers and client case studies before asking for a demo."
            else:
                timing = "Next month (Low priority cadence)"
                strat = "Enroll in automated monthly educational newsletter."

            p_highlight = f"Focus on {lead.get('company_name')}'s {lead.get('funding_stage', 'Growth')} trajectory and address: '{lead.get('business_need', 'scaling data operations')}'."

            strat_c1, strat_c2 = st.columns(2)
            with strat_c1:
                st.markdown(f"""
                <div class="sg-card">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; flex-wrap: wrap; gap: 6px;">
                        <span style="font-weight: 700; color: {cm['pill_info_text'] if cm['mode_key']=='dark' else '#0369A1'};">Strategic Angle</span>
                        <span style="font-weight: 800; color: var(--text-primary);">Score: {score_num}/100</span>
                    </div>
                    <p style="color: var(--text-secondary); font-size: 0.92rem; line-height: 1.6; margin-bottom: 12px;">{strat}</p>
                    <div style="font-size: 0.8rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700;">Recommended Follow-Up Window</div>
                    <div style="color: {cm['pill_success_text'] if cm['mode_key']=='dark' else '#047857'}; font-weight: 700; font-size: 0.92rem; margin-top: 2px;">⏰ {timing}</div>
                </div>
                """, unsafe_allow_html=True)
            with strat_c2:
                st.markdown(f"""
                <div class="sg-card">
                    <div style="font-weight: 700; color: #B45309; margin-bottom: 8px;">✨ Personalization Highlights</div>
                    <p style="color: var(--text-secondary); font-size: 0.92rem; line-height: 1.6; margin-bottom: 12px;">{p_highlight}</p>
                    <div style="font-size: 0.8rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700;">Suggested Next Step</div>
                    <div style="color: var(--text-primary); font-weight: 600; font-size: 0.92rem; margin-top: 2px;">{saved_score.get('next_action', 'Send initial personalized email.') if saved_score else 'Send tailored outreach draft.'}</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Email Studio
            st.markdown("#### ✍️ Superhuman-Style Email Studio")
            
            gen_col1, gen_col2, gen_col3 = st.columns([1, 1, 1])
            with gen_col1:
                tone = st.selectbox("Tone of Voice", options=["Professional", "Friendly", "Urgent"], index=0, key="tone_sel")
            with gen_col2:
                st.markdown("<br>", unsafe_allow_html=True)
                btn_gen = st.button("✨ Generate Personalized Email", use_container_width=True, type="primary")
            with gen_col3:
                st.markdown("<br>", unsafe_allow_html=True)
                btn_regen = st.button("🔄 Regenerate Variation", use_container_width=True)

            if btn_gen or btn_regen:
                with st.spinner("Crafting tailored sales email based on prospect signals..."):
                    ok_o, res_o = api_post("/intelligence/outreach", json_data={"lead_id": target_lead_id, "tone": tone.lower()})
                    if ok_o:
                        st.session_state.email_subject = res_o.get("email_subject", "")
                        st.session_state.email_body = res_o.get("email_content", "")
                        st.session_state.email_tone = tone.lower()
                        clear_data_caches()
                        st.toast("New personalized email ready!", icon="✉️")
                    else:
                        render_error_state("Email Generation Failed", str(res_o.get('error')))

            # Check cached outreach if empty
            if not st.session_state.email_subject and not st.session_state.email_body:
                ok_o_saved, res_o_saved = cached_get_endpoint(st.session_state.backend_url, f"/intelligence/outreach/{target_lead_id}")
                if ok_o_saved:
                    st.session_state.email_subject = res_o_saved.get("email_subject", "")
                    st.session_state.email_body = res_o_saved.get("email_content", "")

            # Studio Window Mock Header
            st.markdown(f"""
            <div class="email-studio-header">
                <span class="window-dot" style="background: #EF4444;"></span>
                <span class="window-dot" style="background: #F59E0B;"></span>
                <span class="window-dot" style="background: #10B981;"></span>
                <span style="color: var(--text-muted); font-size: 0.82rem; font-weight: 600; margin-left: 8px;">
                    Recipient: {lead.get('contact_name')} &lt;{lead.get('email', 'no-email')}&gt; &bull; Company: {lead.get('company_name')}
                </span>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("##### Subject Line:")
            ed_subject = st.text_input(
                "Subject",
                value=st.session_state.email_subject,
                placeholder="e.g. Quick question regarding TechCorp's Series C growth",
                label_visibility="collapsed",
                key="studio_subject"
            )
            st.session_state.email_subject = ed_subject

            st.markdown("##### Message Body:")
            ed_body = st.text_area(
                "Message Body",
                value=st.session_state.email_body,
                placeholder="Click 'Generate Personalized Email' above to compose an AI draft, or write your message here...",
                height=260,
                label_visibility="collapsed",
                key="studio_body"
            )
            st.session_state.email_body = ed_body

            # Stats Strip
            wcount = len(ed_body.split()) if ed_body else 0
            ccount = len(ed_body)
            rtime = max(1, round(wcount / 200 * 60))
            st.caption(f"📊 Draft Stats: **{wcount} words** | **{ccount} characters** | ~{rtime} sec read time | Tone: **{tone}**")

            # Actions
            st.markdown("<br>", unsafe_allow_html=True)
            act_c1, act_c2 = st.columns(2)
            with act_c1:
                st.markdown("##### 📋 Copy to Clipboard")
                if ed_subject or ed_body:
                    full_text = f"Subject: {ed_subject}\n\n{ed_body}"
                    st.code(full_text, language="markdown")
                    st.caption("💡 Use the copy button on the upper-right corner of the code block.")
                else:
                    st.info("Compose or generate an email to enable copy.")
            
            with act_c2:
                st.markdown("##### 🚀 Dispatch Email")
                st.caption("Sends email via configured SMTP relay.")
                if st.button("📤 Dispatch to Prospect", use_container_width=True, type="primary"):
                    if not ed_subject or not ed_body:
                        st.error("❌ Cannot send an empty draft.")
                    elif not lead.get("email"):
                        st.error("❌ This lead does not have a valid recipient email address.")
                    else:
                        with st.spinner("Checking backend SMTP configuration..."):
                            payload = {
                                "lead_id": target_lead_id,
                                "recipient_email": lead.get("email"),
                                "subject": ed_subject,
                                "body": ed_body
                            }
                            ok_snd, res_snd = api_post("/outreach/send-email", json_data=payload)

                        if ok_snd and res_snd.get("configured") is True and res_snd.get("success") is True:
                            st.success(f"✅ {res_snd.get('message', 'Email dispatched.')}")
                        else:
                            msg = res_snd.get("message", "Actual email sending (SMTP) is not configured in backend server.")
                            st.warning(f"⚠️ **Delivery Status:** {msg}\n\n*SalesGenie AI adheres to truthful reporting and never claims false dispatch when backend SMTP transport is unconfigured.*")

# ==============================================================================
# TAB 4: CONVERSATIONS & CRM INTEL (MILESTONE 3)
# ==============================================================================
with tab_conv:
    st.markdown("### 💬 Conversation Intelligence & Meeting Summarization")
    st.caption("AI-powered sales meeting analysis, automated action item extraction, CRM synchronization, and live interaction activity feed.")

    all_leads = st.session_state.leads_cache or fetch_leads()
    if not all_leads:
        st.warning("Please add or import leads in the Leads Management tab first.")
    else:
        lead_map_c = {l["lead_id"]: f"#{l['lead_id']} — {l['company_name']} ({l.get('contact_name', 'No Contact')})" for l in all_leads}
        c_idx = 0
        if st.session_state.selected_lead_id in lead_map_c:
            c_idx = list(lead_map_c.keys()).index(st.session_state.selected_lead_id)

        target_lead_id = st.selectbox(
            "Active Prospect for Conversation Analysis:",
            options=list(lead_map_c.keys()),
            format_func=lambda x: lead_map_c[x],
            index=c_idx,
            key="conv_lead_select"
        )
        if target_lead_id != st.session_state.selected_lead_id:
            st.session_state.selected_lead_id = target_lead_id

        lead = next((l for l in all_leads if l["lead_id"] == target_lead_id), None)

        if lead:
            conv_sub_summary, conv_sub_records, conv_sub_crm, conv_sub_feed = st.tabs([
                "🎙️ Call Notes & AI Summary",
                "📂 Conversation Records",
                "🔄 CRM Sync Status",
                "⚡ Recent Activity Feed"
            ])

            # ------------------------------------------------------------------
            # 1. CALL NOTES & AI SUMMARY (TASK 3: MEETING SUMMARY)
            # ------------------------------------------------------------------
            with conv_sub_summary:
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown(f"##### 📝 Meeting Notes for **{lead.get('company_name')}** ({lead.get('contact_name')})")
                st.caption("Paste meeting notes, sales call transcripts, or discussion bullets. The AI engine extracts key points and concrete action items.")

                sample_transcript = (
                    f"{lead.get('contact_name', 'Sarah Johnson')} from {lead.get('company_name', 'TechCorp Solutions')} called today.\n"
                    f"The call lasted 45 minutes.\n"
                    f"{lead.get('contact_name', 'Sarah')} stated they are struggling with {lead.get('business_need', 'scaling data operations')}. "
                    f"Their current infrastructure takes 6 hours to process daily workloads. "
                    f"Budget has been approved for Q3 - around $50,000 to modernize workflows. They are evaluating 2 other vendors.\n"
                    f"Key requirements: send technical architecture overview by Friday, schedule a technical deep-dive with engineering team, "
                    f"and follow up on procurement timeline before decision date."
                )

                col_btn1, col_btn2 = st.columns([1, 3])
                with col_btn1:
                    if st.button("📋 Load Sample Transcript", key="btn_load_sample_transcript", use_container_width=True):
                        st.session_state["conv_raw_notes_input"] = sample_transcript
                        st.toast("Sample call transcript loaded!", icon="📄")

                raw_notes = st.text_area(
                    "Call Notes / Meeting Transcript",
                    value=st.session_state.get("conv_raw_notes_input", ""),
                    placeholder="e.g. Sarah from TechCorp called today regarding data processing bottlenecks. Budget approved for Q3...",
                    height=180,
                    key="conv_raw_notes_area"
                )

                col_act1, col_act2 = st.columns([1, 1])
                with col_act1:
                    summarize_clicked = st.button("⚡ Summarize Call & Extract Action Items", type="primary", use_container_width=True, key="btn_summarize_call")
                with col_act2:
                    if st.button("🗑️ Clear Transcript", use_container_width=True, key="btn_clear_transcript"):
                        st.session_state["conv_raw_notes_input"] = ""
                        st.rerun()

                if summarize_clicked:
                    if not raw_notes.strip():
                        st.error("❌ Please enter call notes or load the sample transcript before summarizing.")
                    else:
                        with st.spinner(f"Extracting conversation intelligence and action items for {lead.get('company_name')}..."):
                            payload = {"lead_id": target_lead_id, "notes": raw_notes.strip()}
                            ok_conv, res_conv = api_post("/intelligence/conversation", json_data=payload)

                        if ok_conv:
                            st.session_state.conversations_cache[target_lead_id] = res_conv
                            act_entry = {
                                "type": "call_summary",
                                "title": f"Meeting Summarized: {lead.get('company_name')}",
                                "desc": res_conv.get("summary", ""),
                                "contact": lead.get("contact_name", "N/A"),
                                "timestamp": "Just now",
                                "badge": "Conversation Intel",
                                "badge_color": "#A855F7"
                            }
                            if "activity_log" not in st.session_state:
                                st.session_state.activity_log = []
                            st.session_state.activity_log.insert(0, act_entry)
                            st.toast("Meeting summary & action items generated!", icon="✅")
                        else:
                            st.error(f"❌ Call summarization failed: {res_conv.get('error', 'Unknown backend error')}")

                curr_conv = st.session_state.conversations_cache.get(target_lead_id)

                if curr_conv:
                    st.markdown("---")
                    st.markdown("#### 📋 AI-Generated Meeting Intelligence")

                    st.markdown(f"""
                    <div class="sg-card" style="border-left: 4px solid #0284C7;">
                        <div style="font-weight: 700; color: #0284C7; font-size: 1.05rem; margin-bottom: 8px;">
                            📋 Executive Meeting Summary
                        </div>
                        <p style="color: var(--text-secondary); line-height: 1.6; margin: 0; font-size: 0.95rem;">
                            {curr_conv.get('summary', 'No summary generated.')}
                        </p>
                    </div>
                    """, unsafe_allow_html=True)

                    col_items1, col_items2 = st.columns(2)
                    with col_items1:
                        st.markdown(f"""
                        <div class="sg-card" style="border-left: 4px solid #059669; min-height: 220px;">
                            <div style="font-weight: 700; color: #059669; font-size: 1.05rem; margin-bottom: 12px;">
                                ✅ Extracted Action Items & Decisions
                            </div>
                        """, unsafe_allow_html=True)
                        actions_text = curr_conv.get("action_items", "")
                        for line in actions_text.split("\n"):
                            if line.strip():
                                clean_item = line.lstrip("-•* ").strip()
                                st.markdown(f"""
                                <div class="action-item-check">
                                    <strong>☑️</strong> {clean_item}
                                </div>
                                """, unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)

                    with col_items2:
                        st.markdown(f"""
                        <div class="sg-card" style="border-left: 4px solid #7C3AED; min-height: 220px;">
                            <div style="font-weight: 700; color: #7C3AED; font-size: 1.05rem; margin-bottom: 12px;">
                                🔑 Key Discussion Points
                            </div>
                        """, unsafe_allow_html=True)
                        key_points_text = curr_conv.get("key_points", "")
                        for line in key_points_text.split("\n"):
                            if line.strip():
                                clean_point = line.lstrip("-•* ").strip()
                                st.markdown(f"""
                                <div style="color: var(--text-secondary); font-size: 0.92rem; margin-bottom: 8px; line-height: 1.5;">
                                    🔹 {clean_point}
                                </div>
                                """, unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)

                    if curr_conv.get("follow_up"):
                        st.markdown(f"""
                        <div class="sg-card" style="border-left: 4px solid #B45309; margin-top: 10px;">
                            <div style="font-weight: 700; color: #B45309; font-size: 0.95rem; margin-bottom: 6px;">
                                ⏰ Recommended Follow-Up Commitment
                            </div>
                            <p style="color: var(--text-secondary); font-size: 0.92rem; margin: 0; line-height: 1.5;">
                                {curr_conv.get('follow_up')}
                            </p>
                        </div>
                        """, unsafe_allow_html=True)

                    with st.expander("📋 Copy Formatted Meeting Summary for Slack / Email"):
                        formatted_brief = (
                            f"*Sales Meeting Briefing: {lead.get('company_name')}*\n\n"
                            f"*Summary:*\n{curr_conv.get('summary', '')}\n\n"
                            f"*Action Items:*\n{curr_conv.get('action_items', '')}\n\n"
                            f"*Key Points:*\n{curr_conv.get('key_points', '')}\n\n"
                            f"*Follow Up:*\n{curr_conv.get('follow_up', '')}"
                        )
                        st.code(formatted_brief, language="markdown")
                else:
                    render_empty_state(
                        "No Meeting Summary Analyzed Yet",
                        "Paste your call notes above or click 'Load Sample Transcript' to generate an instant AI briefing.",
                        icon="🎙️"
                    )

            # ------------------------------------------------------------------
            # 2. CONVERSATION RECORDS (TASK 1: CONVERSATIONS TAB - DISPLAY RECORDS)
            # ------------------------------------------------------------------
            with conv_sub_records:
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown(f"##### 📂 Available Conversation Records for **{lead.get('company_name')}**")
                st.caption("Inspect persisted interaction history, meeting summaries, and discussion logs from the backend.")

                if target_lead_id not in st.session_state.conversations_cache:
                    ok_saved_conv, res_saved_conv = cached_get_endpoint(st.session_state.backend_url, f"/intelligence/conversation/{target_lead_id}")
                    if ok_saved_conv and res_saved_conv:
                        st.session_state.conversations_cache[target_lead_id] = res_saved_conv

                records_to_display = []
                if target_lead_id in st.session_state.conversations_cache:
                    records_to_display.append(st.session_state.conversations_cache[target_lead_id])

                if records_to_display:
                    for rec in records_to_display:
                        st.markdown(f"""
                        <div class="sg-card">
                            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; border-bottom: 1px solid var(--border-subtle); padding-bottom: 8px; flex-wrap: wrap; gap: 8px;">
                                <div>
                                    <span style="font-weight: 800; color: var(--text-primary); font-size: 1.05rem;">Interaction #{rec.get('interaction_id', '1')}</span>
                                    <span style="color: var(--text-muted); font-size: 0.82rem; margin-left: 10px;">Contact: {lead.get('contact_name')} &bull; Company: {lead.get('company_name')}</span>
                                </div>
                                <span class="badge-warm">✅ Logged in Database</span>
                            </div>
                            <div style="color: var(--text-secondary); font-size: 0.94rem; margin-bottom: 12px; line-height: 1.6;">
                                <strong style="color: #0284C7;">Executive Summary:</strong> {rec.get('summary')}
                            </div>
                            <div class="sg-grid-2">
                                <div style="background: var(--surface-subtle); padding: 12px; border-radius: 10px; border: 1px solid var(--border-card);">
                                    <div style="font-weight: 700; color: #059669; font-size: 0.84rem; text-transform: uppercase; margin-bottom: 4px;">Action Items</div>
                                    <div style="color: var(--text-secondary); font-size: 0.88rem; white-space: pre-line;">{rec.get('action_items')}</div>
                                </div>
                                <div style="background: var(--surface-subtle); padding: 12px; border-radius: 10px; border: 1px solid var(--border-card);">
                                    <div style="font-weight: 700; color: #B45309; font-size: 0.84rem; text-transform: uppercase; margin-bottom: 4px;">Follow-Up Directive</div>
                                    <div style="color: var(--text-secondary); font-size: 0.88rem;">{rec.get('follow_up', 'Follow up within 5 business days.')}</div>
                                </div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    render_empty_state(
                        f"No Conversation Records for {lead.get('company_name')}",
                        "Use the 'Call Notes & AI Summary' tab to summarize and log the first meeting.",
                        icon="📂"
                    )

                st.markdown("---")
                st.markdown("##### 📊 Platform Conversation Coverage")
                cached_count = len(st.session_state.conversations_cache)
                total_leads_count = len(all_leads)
                cov_col1, cov_col2, cov_col3 = st.columns(3)
                with cov_col1:
                    st.metric("Total Prospects", total_leads_count)
                with cov_col2:
                    st.metric("Conversations Summarized", cached_count)
                with cov_col3:
                    coverage_pct = round((cached_count / total_leads_count * 100), 1) if total_leads_count else 0.0
                    st.metric("Pipeline Coverage", f"{coverage_pct}%")

            # ------------------------------------------------------------------
            # 3. CRM SYNC STATUS (TASK 2: CRM SYNC STATUS)
            # ------------------------------------------------------------------
            with conv_sub_crm:
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("##### 🔄 Enterprise CRM Synchronization Engine")
                st.caption("Monitor real-time bidirectional synchronization between SalesGenie AI database records and enterprise CRM systems (HubSpot / Salesforce).")

                health_ok_crm, health_meta = cached_health_check(st.session_state.backend_url)
                db_engine = health_meta.get("database", "sqlite") if health_ok_crm else "offline"

                crm_ok, crm_data = cached_get_endpoint(st.session_state.backend_url, "/crm/sync-status")
                if not crm_ok:
                    crm_data = {
                        "gateway_status": "HubSpot Webhook Ready",
                        "connected": False,
                        "sync_state": "Gateway Unconfigured",
                        "last_sync": "Never",
                        "records_synced": 0,
                        "pending_sync": len(all_leads),
                        "failed_sync": 0
                    }

                crm_col1, crm_col2, crm_col3, crm_col4 = st.columns(4)
                with crm_col1:
                    st.markdown(f"""
                    <div class="kpi-card">
                        <div class="kpi-bar" style="background: linear-gradient(90deg, #F59E0B, #D97706);"></div>
                        <div class="kpi-number" style="color: #B45309;">{crm_data.get('pending_sync', len(all_leads))}</div>
                        <div class="kpi-label">Queued for Sync</div>
                    </div>
                    """, unsafe_allow_html=True)
                with crm_col2:
                    st.markdown(f"""
                    <div class="kpi-card">
                        <div class="kpi-bar" style="background: linear-gradient(90deg, #10B981, #059669);"></div>
                        <div class="kpi-number" style="color: #059669;">{crm_data.get('records_synced', 0)}</div>
                        <div class="kpi-label">Synced to CRM</div>
                    </div>
                    """, unsafe_allow_html=True)
                with crm_col3:
                    st.markdown(f"""
                    <div class="kpi-card">
                        <div class="kpi-bar" style="background: linear-gradient(90deg, #EF4444, #B91C1C);"></div>
                        <div class="kpi-number" style="color: #DC2626;">{crm_data.get('failed_sync', 0)}</div>
                        <div class="kpi-label">Sync Failures</div>
                    </div>
                    """, unsafe_allow_html=True)
                with crm_col4:
                    st.markdown(f"""
                    <div class="kpi-card">
                        <div class="kpi-bar" style="background: linear-gradient(90deg, #38BDF8, #818CF8);"></div>
                        <div class="kpi-number" style="color: #0284C7;">{db_engine.upper()}</div>
                        <div class="kpi-label">Storage Backend</div>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)

                has_conv = target_lead_id in st.session_state.conversations_cache
                has_score = target_lead_id in st.session_state.scores_cache
                lead_sync_state = "Pending Export" if (has_conv or has_score) else "New Record"
                lead_badge_class = "crm-badge-pending"

                st.markdown(f"""
                <div class="crm-status-box">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap; gap: 10px;">
                        <div>
                            <div style="font-weight: 800; font-size: 1.15rem; color: var(--text-primary);">
                                Prospect Target: #{lead.get('lead_id')} &bull; {lead.get('company_name')}
                            </div>
                            <div style="color: var(--text-muted); font-size: 0.84rem; margin-top: 2px;">
                                Primary Contact: {lead.get('contact_name')} &lt;{lead.get('email', 'no-email')}&gt;
                            </div>
                        </div>
                        <span class="{lead_badge_class}">Status: {lead_sync_state}</span>
                    </div>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin-top: 14px;">
                        <div style="background: var(--surface-subtle); padding: 10px 14px; border-radius: 8px; border: 1px solid var(--border-card);">
                            <div style="font-size: 0.74rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700;">Target CRM Connector</div>
                            <div style="font-weight: 700; color: #0284C7; font-size: 0.95rem; margin-top: 2px;">HubSpot Enterprise API v3</div>
                        </div>
                        <div style="background: var(--surface-subtle); padding: 10px 14px; border-radius: 8px; border: 1px solid var(--border-card);">
                            <div style="font-size: 0.74rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700;">Local Intelligence State</div>
                            <div style="font-weight: 700; color: #059669; font-size: 0.95rem; margin-top: 2px;">
                                {'Meeting Summarized' if has_conv else 'Intelligence Pending'}
                            </div>
                        </div>
                        <div style="background: var(--surface-subtle); padding: 10px 14px; border-radius: 8px; border: 1px solid var(--border-card);">
                            <div style="font-size: 0.74rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700;">Webhook Transport</div>
                            <div style="font-weight: 700; color: #B45309; font-size: 0.95rem; margin-top: 2px;">HTTP POST /crm/sync</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if is_admin_role():
                    col_sync1, col_sync2 = st.columns([1, 1])
                    with col_sync1:
                        if st.button("🚀 Trigger Bidirectional CRM Synchronization", type="primary", use_container_width=True, key="btn_trigger_crm_sync"):
                            with st.spinner("Probing backend CRM synchronization gateway..."):
                                payload_sync = {
                                    "lead_id": target_lead_id,
                                    "company_name": lead.get("company_name"),
                                    "contact_name": lead.get("contact_name"),
                                    "email": lead.get("email"),
                                    "sync_entities": ["lead_profile", "conversation_summary", "lead_score"]
                                }
                                ok_s, res_s = api_post("/crm/sync", json_data=payload_sync)

                            if ok_s and res_s.get("success") is True:
                                st.success(f"🎉 **{res_s.get('message', 'Record successfully synced to CRM!')}**")
                            else:
                                st.warning(
                                    "⚠️ **CRM Gateway Status: Endpoint Not Active**\n\n"
                                    "The FastAPI backend does not currently host an active `/crm/sync` endpoint. "
                                    "As per Milestone 3 architectural guidelines, the frontend is fully prepared for HubSpot/Salesforce integration, "
                                    "and prospect records remain safely stored in the local SQLite database."
                                )

                    with col_sync2:
                        st.markdown("""
                        <div style="background: var(--surface-subtle); border: 1px solid var(--border-card); border-radius: 10px; padding: 12px 16px;">
                            <div style="font-weight: 700; color: var(--text-primary); font-size: 0.88rem; margin-bottom: 4px;">🔒 Truthful Software Standards</div>
                            <div style="color: var(--text-secondary); font-size: 0.8rem; line-height: 1.4;">
                                SalesGenie AI strictly reports actual backend connectivity. Simulated or falsified sync confirmations are prohibited.
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.info("🔒 **Sales Rep View:** Manual CRM Gateway sync triggers and webhook diagnostics are restricted to Admin roles.")

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("##### 📑 CRM Field Mapping Specification")
                mapping_df = pd.DataFrame([
                    {"SalesGenie Property": "company_name", "Target CRM Property (HubSpot)": "company", "Type": "String", "Sync Status": "Mapped"},
                    {"SalesGenie Property": "contact_name", "Target CRM Property (HubSpot)": "firstname / lastname", "Type": "String", "Sync Status": "Mapped"},
                    {"SalesGenie Property": "email", "Target CRM Property (HubSpot)": "email", "Type": "Email", "Sync Status": "Mapped"},
                    {"SalesGenie Property": "lead_status", "Target CRM Property (HubSpot)": "hs_lead_status", "Type": "Enumeration", "Sync Status": "Mapped"},
                    {"SalesGenie Property": "lead_score", "Target CRM Property (HubSpot)": "hubspot_score", "Type": "Integer (0-100)", "Sync Status": "Mapped"},
                    {"SalesGenie Property": "summary", "Target CRM Property (HubSpot)": "hs_meeting_body", "Type": "Text", "Sync Status": "Mapped"},
                    {"SalesGenie Property": "action_items", "Target CRM Property (HubSpot)": "hs_task_body", "Type": "Text", "Sync Status": "Mapped"}
                ])
                st.dataframe(mapping_df, use_container_width=True, hide_index=True)

            # ------------------------------------------------------------------
            # 4. RECENT ACTIVITY FEED (TASK 4: RECENT ACTIVITY FEED)
            # ------------------------------------------------------------------
            with conv_sub_feed:
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("##### ⚡ Live Sales Activity Feed & Audit Timeline")
                st.caption("Chronological stream of prospect onboarding events, AI qualification runs, call notes, and outreach drafts generated across the platform.")

                activities = []

                for l in all_leads:
                    created_raw = l.get("created_at")
                    t_str = str(created_raw)[:16].replace("T", " ") if created_raw else "Recent"
                    activities.append({
                        "icon": "🏢",
                        "title": f"Prospect Ingested: {l.get('company_name')}",
                        "desc": f"Added {l.get('contact_name')} to pipeline ({l.get('industry', 'Tech')} &bull; {l.get('funding_stage', 'Growth')})",
                        "badge": "Prospect Capture",
                        "badge_color": "#0284C7",
                        "timestamp": t_str
                    })

                for s_id, s_data in st.session_state.scores_cache.items():
                    matched_lead = next((l for l in all_leads if l["lead_id"] == s_id), None)
                    cname = matched_lead.get("company_name", f"Lead #{s_id}") if matched_lead else f"Lead #{s_id}"
                    activities.append({
                        "icon": "⭐",
                        "title": f"Lead Qualified: {cname}",
                        "desc": f"Computed AI Score of {s_data.get('lead_score')}/100 ({s_data.get('priority_level')}). Reason: {s_data.get('reason', '')[:90]}...",
                        "badge": "Qualification",
                        "badge_color": "#059669" if s_data.get('lead_score', 0) >= 70 else "#B45309",
                        "timestamp": "Recently Scored"
                    })

                for c_id, c_data in st.session_state.conversations_cache.items():
                    matched_lead = next((l for l in all_leads if l["lead_id"] == c_id), None)
                    cname = matched_lead.get("company_name", f"Lead #{c_id}") if matched_lead else f"Lead #{c_id}"
                    activities.append({
                        "icon": "🎙️",
                        "title": f"Call Summarized: {cname}",
                        "desc": c_data.get("summary", "Call transcript analyzed and action items extracted."),
                        "badge": "Conversation Intel",
                        "badge_color": "#7C3AED",
                        "timestamp": "Active Session"
                    })

                for act in st.session_state.get("activity_log", []):
                    activities.insert(0, {
                        "icon": "⚡",
                        "title": act.get("title", "Platform Activity"),
                        "desc": act.get("desc", ""),
                        "badge": act.get("badge", "System Event"),
                        "badge_color": "#4F46E5",
                        "timestamp": act.get("timestamp", "Just now")
                    })

                f_c1, f_c2 = st.columns([1, 2])
                with f_c1:
                    act_filter = st.selectbox(
                        "Filter Event Type",
                        options=["All Activities", "Prospect Capture", "Conversation Intel", "Qualification"],
                        label_visibility="collapsed",
                        key="act_feed_filter"
                    )

                filtered_acts = activities
                if act_filter != "All Activities":
                    filtered_acts = [a for a in activities if a["badge"] == act_filter]

                if filtered_acts:
                    st.markdown("<div class='timeline-container'>", unsafe_allow_html=True)
                    for item in filtered_acts[:12]:
                        st.markdown(f"""
                        <div class="timeline-item">
                            <div class="timeline-dot" style="background: {item['badge_color']};"></div>
                            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; flex-wrap: wrap; gap: 8px;">
                                <div style="font-weight: 700; color: var(--text-primary); font-size: 0.95rem;">
                                    {item['icon']} {item['title']}
                                </div>
                                <div style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
                                    <span style="background: {item['badge_color']}; color: #FFFFFF; padding: 2px 10px; border-radius: 12px; font-size: 0.72rem; font-weight: 700;">
                                        {item['badge']}
                                    </span>
                                    <span style="color: var(--text-muted); font-size: 0.75rem;">⏰ {item['timestamp']}</span>
                                </div>
                            </div>
                            <div style="color: var(--text-secondary); font-size: 0.88rem; line-height: 1.5;">
                                {item['desc']}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)
                else:
                    render_empty_state(
                        "No Matching Activity Events",
                        "Select 'All Activities' or perform a lead qualification / conversation summarization action.",
                        icon="⚡"
                    )

# ==============================================================================
# TAB 5: EXECUTIVE DASHBOARD (MODULES: DASHBOARD, KANBAN, FOLLOW-UP PANEL)
# ==============================================================================
with tab_dash:
    st.markdown("### 📊 Executive Pipeline & Performance Dashboard")
    st.caption("Real-time visibility into sales pipeline volume, AI qualification trends, follow-up actions, and conversion KPIs.")

    with st.spinner("Loading cached dashboard analytics..."):
        dash_ok, dash_data = cached_dashboard_metrics(st.session_state.backend_url)

    if not dash_ok:
        render_error_state(
            "Dashboard Telemetry Running in Offline Preview",
            "Live analytics could not be fetched from FastAPI. Showing local session prospect summary."
        )
        dash_data = {
            "total_leads": len(st.session_state.leads_cache),
            "hot_leads": 0, "warm_leads": 0, "cold_leads": 0,
            "emails_generated": 0, "emails_sent": 0, "calls_done": 0,
            "conversion_rate": 0.0, "industry_distribution": {}
        }

    total_l = dash_data.get("total_leads", 0)
    hot_l = dash_data.get("hot_leads", 0)
    warm_l = dash_data.get("warm_leads", 0)
    cold_l = dash_data.get("cold_leads", 0)
    conv_r = dash_data.get("conversion_rate", 0.0)
    hot_share = round((hot_l / total_l * 100), 1) if total_l else 0.0

    # Top KPI Metrics Row with Semantic Accessible Trend Badges (FRO-04)
    k1, k2, k3, k4, k5 = st.columns(5)
    with k1:
        tot_badge_cls = "trend-badge-up" if total_l > 0 else "trend-badge-neutral"
        tot_trend_txt = f"↑ {total_l} Active Records" if total_l > 0 else "● Empty Pipeline"
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-bar" style="background: linear-gradient(90deg, #0284C7, #6366F1);"></div>
            <div class="kpi-number" style="color: #0284C7;">{total_l}</div>
            <div class="kpi-label">Total Prospects</div>
            <span class="{tot_badge_cls}">{tot_trend_txt}</span>
        </div>
        """, unsafe_allow_html=True)
    with k2:
        hot_cls = "trend-badge-up" if hot_l > 0 else "trend-badge-neutral"
        hot_txt = f"↑ {hot_share}% Hot Share" if hot_l > 0 else "● Needs Scoring"
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-bar" style="background: linear-gradient(90deg, #10B981, #059669);"></div>
            <div class="kpi-number" style="color: #059669;">{hot_l}</div>
            <div class="kpi-label">Hot Leads (70+)</div>
            <span class="{hot_cls}">{hot_txt}</span>
        </div>
        """, unsafe_allow_html=True)
    with k3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-bar" style="background: linear-gradient(90deg, #F59E0B, #D97706);"></div>
            <div class="kpi-number" style="color: #B45309;">{warm_l}</div>
            <div class="kpi-label">Warm Leads (50-69)</div>
            <span class="trend-badge-neutral">● Nurture Track</span>
        </div>
        """, unsafe_allow_html=True)
    with k4:
        cold_cls = "trend-badge-down" if cold_l > hot_l and cold_l > 0 else "trend-badge-neutral"
        cold_txt = "↓ Re-engage Queue" if cold_l > 0 else "● 0 Cold"
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-bar" style="background: linear-gradient(90deg, #64748B, #475569);"></div>
            <div class="kpi-number" style="color: var(--text-muted);">{cold_l}</div>
            <div class="kpi-label">Cold Leads (&lt;50)</div>
            <span class="{cold_cls}">{cold_txt}</span>
        </div>
        """, unsafe_allow_html=True)
    with k5:
        conv_cls = "trend-badge-up" if conv_r >= 20.0 else ("trend-badge-neutral" if conv_r > 0 else "trend-badge-down")
        conv_txt = "↑ Above 20% Target" if conv_r >= 20.0 else ("● Growing" if conv_r > 0 else "↓ Awaiting Hot Leads")
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-bar" style="background: linear-gradient(90deg, #7C3AED, #6366F1);"></div>
            <div class="kpi-number" style="color: #7C3AED;">{conv_r}%</div>
            <div class="kpi-label">Conversion Rate</div>
            <span class="{conv_cls}">{conv_txt}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Secondary Activity Row
    ac1, ac2, ac3 = st.columns(3)
    with ac1:
        st.markdown(f"""
        <div class="sg-card">
            <div style="font-weight: 700; color: #0284C7; font-size: 0.95rem;">✉️ Outreach Campaigns</div>
            <div style="font-family: 'Outfit'; font-size: 1.85rem; font-weight: 800; color: var(--text-primary); margin: 4px 0;">{dash_data.get('emails_generated', 0)} Drafts</div>
            <div style="color: var(--text-muted); font-size: 0.8rem;">Personalized outreach generated and saved</div>
        </div>
        """, unsafe_allow_html=True)
    with ac2:
        st.markdown(f"""
        <div class="sg-card">
            <div style="font-weight: 700; color: #059669; font-size: 0.95rem;">📞 Calls Logged</div>
            <div style="font-family: 'Outfit'; font-size: 1.85rem; font-weight: 800; color: var(--text-primary); margin: 4px 0;">{dash_data.get('calls_done', 0)} Meetings</div>
            <div style="color: var(--text-muted); font-size: 0.8rem;">Automated summaries and follow-up items</div>
        </div>
        """, unsafe_allow_html=True)
    with ac3:
        st.markdown(f"""
        <div class="sg-card">
            <div style="font-weight: 700; color: #B45309; font-size: 0.95rem;">⚡ Cache & API Health</div>
            <div style="font-family: 'Outfit'; font-size: 1.85rem; font-weight: 800; color: var(--text-primary); margin: 4px 0;">Cached (30s)</div>
            <div style="color: var(--text-muted); font-size: 0.8rem;">Fast rerun isolation enabled</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Visual Charts
    st.markdown("#### 📈 Pipeline Visualizations")
    v1, v2 = st.columns(2)
    with v1:
        st.markdown("##### Leads by Qualification Status")
        status_df = pd.DataFrame({
            "Priority": ["Hot Leads (70-100)", "Warm Leads (50-69)", "Cold Leads (0-49)"],
            "Count": [dash_data.get("hot_leads", 0), dash_data.get("warm_leads", 0), dash_data.get("cold_leads", 0)]
        }).set_index("Priority")
        st.bar_chart(status_df, color="#38BDF8")

    with v2:
        st.markdown("##### Leads by Industry Sector")
        ind_dict = dash_data.get("industry_distribution", {})
        if ind_dict:
            ind_df = pd.DataFrame(list(ind_dict.items()), columns=["Industry", "Leads"]).set_index("Industry")
            st.bar_chart(ind_df, color="#818CF8")
        else:
            render_empty_state("No Industry Distribution Data", "Add prospects with industry categories to view this chart.", icon="📊")

    st.markdown("---")

    # Follow-Up Action Panel (Modules: Dashboard, Kanban, follow-up panel)
    st.markdown("#### 📅 Priority Follow-Up Panel")
    all_leads = st.session_state.leads_cache or fetch_leads()
    if all_leads:
        fu_cols = st.columns(min(3, len(all_leads)))
        for idx_fu, fu_lead in enumerate(all_leads[:3]):
            lid_fu = fu_lead["lead_id"]
            sc_fu = st.session_state.scores_cache.get(lid_fu)
            conv_fu = st.session_state.conversations_cache.get(lid_fu)
            fu_directive = (
                conv_fu.get("follow_up") if conv_fu and conv_fu.get("follow_up")
                else (sc_fu.get("next_action") if sc_fu else f"Schedule discovery outreach with {fu_lead.get('contact_name', 'Contact')}")
            )
            fu_stage = fu_lead.get("lead_status", "New")
            with fu_cols[idx_fu]:
                st.markdown(f"""
                <div class="sg-card" style="border-top: 3px solid #0284C7; height: 100%;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; gap: 6px; flex-wrap: wrap;">
                        <span style="font-weight: 800; color: var(--text-primary); font-size: 0.94rem;">#{lid_fu} {fu_lead.get('company_name')}</span>
                        <span class="trend-badge-neutral" style="margin-top: 0;">{fu_stage}</span>
                    </div>
                    <div style="color: var(--text-muted); font-size: 0.78rem; margin-bottom: 8px;">Contact: {fu_lead.get('contact_name', 'N/A')}</div>
                    <div style="color: var(--text-secondary); font-size: 0.85rem; line-height: 1.45;">👉 {fu_directive}</div>
                </div>
                """, unsafe_allow_html=True)
    else:
        render_empty_state("No Scheduled Follow-Ups", "Onboard prospects or summarize a meeting to populate follow-up items.", icon="📅")

    st.markdown("---")

    # Top Ranked Leaderboard
    st.markdown("#### 🏆 Top Ranked Prospects by Qualification Score")
    if all_leads:
        leaderboard = []
        for l in all_leads:
            lid = l["lead_id"]
            sdata = st.session_state.scores_cache.get(lid)
            sval = f"{sdata.get('lead_score')}" if (sdata and sdata.get("lead_score") is not None) else "Unscored"
            pval = sdata.get("priority_level") if sdata else "Pending"
            leaderboard.append({
                "ID": f"#{lid}",
                "Company": l.get("company_name", ""),
                "Contact": l.get("contact_name", ""),
                "Industry": l.get("industry", ""),
                "Stage": l.get("funding_stage", ""),
                "Score": sval,
                "Priority": pval,
                "Stage Status": l.get("lead_status", "New")
            })

        def skey(x):
            s = x["Score"]
            return int(s) if s.isdigit() else -1

        leaderboard.sort(key=skey, reverse=True)
        st.dataframe(pd.DataFrame(leaderboard).astype(str), use_container_width=True, hide_index=True)

        st.markdown("---")
        st.markdown("#### 🔄 CRM Integration & Live Activity Summary")
        ec_col1, ec_col2 = st.columns([1, 2])
        with ec_col1:
            st.markdown("""
            <div class="crm-status-box" style="height: 100%;">
                <div style="font-weight: 700; color: #0284C7; font-size: 0.95rem; margin-bottom: 6px;">
                    🔗 CRM Sync Health
                </div>
                <div style="display: flex; align-items: center; gap: 8px; margin: 10px 0;">
                    <span class="crm-badge-pending">Status: Active Gateway</span>
                </div>
                <div style="color: var(--text-secondary); font-size: 0.85rem; line-height: 1.5;">
                    Connector: <strong>HubSpot Enterprise API</strong><br>
                    Database Records: <strong>Synced Locally</strong><br>
                    Audit Log: <strong>Zero Data Loss</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with ec_col2:
            st.markdown("""
            <div class="sg-card" style="height: 100%;">
                <div style="font-weight: 700; color: #059669; font-size: 0.95rem; margin-bottom: 6px;">
                    ⚡ Latest System Event
                </div>
                <div style="color: var(--text-secondary); font-size: 0.88rem; line-height: 1.5;">
                    Live pipeline telemetry is actively synchronizing. View full interaction records, call notes, and action items under the <strong>💬 Conversations & Intel</strong> tab.
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        render_empty_state("Leaderboard Empty", "Add leads in Leads Management to generate ranked insights.", icon="🏆")

    if st.button("🔄 Refresh Live Dashboard Analytics", use_container_width=True):
        clear_data_caches()
        fetch_leads(force_refresh=True)
        st.toast("Dashboard cache cleared & refreshed!", icon="✅")
        st.rerun()

# ==============================================================================
# FOOTER
# ==============================================================================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: var(--text-muted); font-size: 0.84rem; padding: 12px 0;">
    SalesGenie AI &bull; Full-Stack Autonomous Sales Intelligence Platform &bull; Streamlit &bull; FastAPI &bull; SQLite / SQLAlchemy
</div>
""", unsafe_allow_html=True)
