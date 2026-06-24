import streamlit as st
from PIL import Image, ImageDraw
import random

# Set page configuration
st.set_page_config(
    page_title="스마트 컬러 코디네이터",
    page_icon="👔",
    layout="centered"
)

# Color database with HEX codes and descriptive Korean names
COLOR_PALETTE = {
    "네이비 (Navy)": "#1B2A4A",
    "차콜 (Charcoal)": "#36454F",
    "베이지 (Beige)": "#F5F5DC",
    "카키 (Khaki)": "#4B5320",
    "버건디 (Burgundy)": "#800020",
    "올리브 그린 (Olive)": "#808000",
    "크림 (Cream)": "#FFFDD0",
    "스카이 블루 (Sky Blue)": "#87CEEB",
    "블랙 (Black)": "#000000",
    "화이트 (White)": "#FFFFFF"
}

# Color logic mappings for combinations based on fashion rules and harmony
HARMONY_RULES = {
    "#1B2A4A": { # Navy
        "Tone-on-Tone": ["#87CEEB", "#FFFFFF", "#1B2A4A"],
        "Complementary": ["#F5F5DC", "#FFFDD0"],
        "Point": ["#800020"]
    },
    "#36454F": { # Charcoal
        "Tone-on-Tone": ["#FFFFFF", "#000000"],
        "Complementary": ["#F5F5DC", "#87CEEB"],
        "Point": ["#800020", "#4B5320"]
    },
    "#F5F5DC": { # Beige
        "Tone-on-Tone": ["#FFFDD0", "#FFFFFF"],
        "Complementary": ["#1B2A4A", "#4B5320"],
        "Point": ["#800020"]
    },
    "#4B5320": { # Khaki
        "Tone-on-Tone": ["#808000", "#FFFDD0"],
        "Complementary": ["#1B2A4A", "#FFFFFF"],
        "Point": ["#800020"]
    },
    "#800020": { # Burgundy
        "Tone-on-Tone": ["#FFFFFF", "#000000"],
        "Complementary": ["#36454F", "#F5F5DC"],
        "Point": ["#1B2A4A"]
    },
    "#808000": { # Olive
        "Tone-on-Tone": ["#FFFDD0", "#4B5320"],
        "Complementary": ["#1B2A4A", "#FFFFFF"],
        "Point": ["#36454F"]
    },
    "#FFFDD0": { # Cream
        "Tone-on-Tone": ["#F5F5DC", "#FFFFFF"],
        "Complementary": ["#1B2A4A", "#36454F"],
        "Point": ["#800020"]
    },
    "#87CEEB": { # Sky Blue
        "Tone-on-Tone": ["#1B2A4A", "#FFFFFF"],
        "Complementary": ["#F5F5DC", "#FFFDD0"],
        "Point": ["#800020"]
    },
    "#000000": { # Black
        "Tone-on-Tone": ["#36454F", "#FFFFFF"],
        "Complementary": ["#FFFDD0", "#F5F5DC"],
        "Point": ["#800020", "#87CEEB", "#4B5320"]
    },
    "#FFFFFF": { # White
        "Tone-on-Tone": ["#FFFDD0", "#36454F"],
        "Complementary": ["#1B2A4A", "#000000"],
        "Point": ["#800020", "#4B5320"]
    }
}

# Find color name by hex
def get_color_name(hex_val):
    for name, hex_code in COLOR_PALETTE.items():
        if hex_code == hex_val:
            return name
    return hex_val

st.title("👔 스마트 색상 매칭 퍼스널 코디네이터")
st.markdown("---")
st.markdown("### 💡 AI 바이브 코딩으로 구현된 패션 매칭 웹 서비스")
st.write("보유하고 계신 메인 의류의 색상과 연출하고 싶은 분위기를 선택해 주세요. 패션 색채학 기반 최고의 코디 조합을 제안합니다.")

# Sidebar controls
st.sidebar.header("🎨 옵션 선택")
selected_name = st.sidebar.selectbox("기본 의류 색상 (상의/아우터 기준):", list(COLOR_PALETTE.keys()))
selected_hex = COLOR_PALETTE[selected_name]

style_mood = st.sidebar.radio(
    "원하는 스타일 무드:",
    ["Tone-on-Tone (단정하고 안정적인 무드)", "Complementary (트렌디하고 대비감 있는 무드)", "Point Color (센스 있는 포인트 컬러 무드)"]
)

# Map radio choice to dict key
if "Tone-on-Tone" in style_mood:
    mood_key = "Tone-on-Tone"
elif "Complementary" in style_mood:
    mood_key = "Complementary"
else:
    mood_key = "Point"

# Generate recommendation based on inputs
recommendations = HARMONY_RULES.get(selected_hex, {}).get(mood_key, ["#FFFFFF"])

# Display Selected Option Details
st.subheader("📌 내가 선택한 베이스 컬러")
cols = st.columns([1, 4])
with cols[0]:
    st.markdown(f'<div style="background-color:{selected_hex}; width:70px; height:70px; border-radius:10px; border:1px solid #ddd;"></div>', unsafe_style_allowed=True)
with cols[1]:
    st.markdown(f"**색상명:** {selected_name}")
    st.markdown(f"**헥사코드:** `{selected_hex}`")

st.markdown("---")
st.subheader(f"✨ 추천 {mood_key} 코디네이션 결과")

# Display Recommended Items
rec_cols = st.columns(len(recommendations))
items = ["추천 하의(Pants)", "추천 이너/아우터(Match)", "추천 액세서리/신발(Acc)"]

for i, rec_hex in enumerate(recommendations):
    if i < len(items):
        with rec_cols[i]:
            st.markdown(f"##### {items[i]}")
            st.markdown(f'<div style="background-color:{rec_hex}; width:100%; height:100px; border-radius:8px; border:1px solid #ddd; margin-bottom:10px;"></div>', unsafe_style_allowed=True)
            st.markdown(f"**{get_color_name(rec_hex)}**")
            st.markdown(f"`{rec_hex}`")

st.markdown("---")
# Interactive Tip / Suggestion box
st.info(f"💡 **스타일링 가이드:** {selected_name} 컬러를 베이스로 {mood_key} 조합을 구성할 때는 전체 룩의 60% 이상을 메인 컬러로 유지하고, 매칭 컬러를 적절한 면적으로 배분하면 훨씬 안정감 있는 실루엣을 완성할 수 있습니다.")
