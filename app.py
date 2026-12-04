
import streamlit as st
import streamlit.components.v1 as components
import random

st.set_page_config(
    page_title="Mini Golf Game",
    page_icon="⛳",
    layout="wide"
)

# Initialize game
if "score" not in st.session_state:
    st.session_state.score = 0

if "shots" not in st.session_state:
    st.session_state.shots = 0

if "level" not in st.session_state:
    st.session_state.level = 1

st.title("⛳ MINI GOLF CHAMPIONSHIP")
st.caption("Play golf, aim your shot, and get the ball into the hole!")

# Scoreboard
col1, col2, col3 = st.columns(3)

col1.metric("🏆 Total Score", st.session_state.score)
col2.metric("🏌️ Shots", st.session_state.shots)
col3.metric("🌳 Level", st.session_state.level)

st.divider()

# Game controls
st.subheader("🏌️ Your Golf Course")

power = st.slider("Swing Power", 1, 100, 50)
angle = st.slider("Swing Angle", 0, 180, 45)

# HTML game
html_code = f"""
<!DOCTYPE html>
<html>
<head>
<style>

body {{
    margin: 0;
    background: #182b20;
    font-family: Arial;
    color: white;
}}

.game {{
    width: 100%;
    height: 420px;
    background: linear-gradient(#55a85a, #237d40);
    border: 5px solid #ffffff;
    border-radius: 15px;
    position: relative;
    overflow: hidden;
}}

.grass {{
    position: absolute;
    width: 100%;
    height: 100%;
    background:
    radial-gradient(ellipse, #b6d68c 0%, #64a957 60%, #28783b 100%);
}}

.hole {{
    position: absolute;
    right: 12%;
    top: 47%;
    width: 45px;
    height: 20px;
    background: black;
    border-radius: 50%;
}}

.flag {{
    position: absolute;
    right: 14%;
    top: 23%;
    height: 100px;
    border-left: 4px solid white;
}}

.flag::after {{
    content: "🚩";
    position: absolute;
    top: -10px;
    left: 4px;
    font-size: 25px;
}}

.ball {{
    position: absolute;
    left: 10%;
    top: 48%;
    width: 22px;
    height: 22px;
    background: white;
    border-radius: 50%;
    box-shadow: 2px 3px 5px #333;
    transition: all 1s ease;
}}

.info {{
    position: absolute;
    bottom: 10px;
    left: 15px;
    font-weight: bold;
}}

button {{
    background: #ffcc33;
    color: #222;
    padding: 12px 25px;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    cursor: pointer;
}}

</style>
</head>

<body>

<div class="game">
    <div class="grass"></div>
    <div class="flag"></div>
    <div class="hole"></div>
    <div class="ball" id="ball"></div>

    <div class="info">
        ⛳ MINI GOLF COURSE
    </div>
</div>

<br>

<button onclick="hitBall()">SWING!</button>
<button onclick="resetBall()">RESET BALL</button>

<script>

let x = 10;
let y = 48;

function hitBall() {{

    let power = {power};
    let angle = {angle};

    let distance = power * 0.55;

    let radians = angle * Math.PI / 180;

    x += distance * Math.cos(radians) / 2;
    y -= distance * Math.sin(radians) / 3;

    x = Math.min(90, Math.max(2, x));
    y = Math.min(85, Math.max(5, y));

    let ball = document.getElementById("ball");

    ball.style.left = x + "%";
    ball.style.top = y + "%";

    if (x > 80 && y > 35 && y < 60) {{
        alert("🎉 HOLE IN ONE! Great shot!");
    }}
}}

function resetBall() {{
    x = 10;
    y = 48;

    let ball = document.getElementById("ball");
    ball.style.left = x + "%";
    ball.style.top = y + "%";
}}

</script>

</body>
</html>
"""

components.html(html_code, height=500)

st.divider()

# Streamlit game controls
st.subheader("🎮 Game Actions")

col1, col2 = st.columns(2)

with col1:
    if st.button("🏌️ Record Shot", use_container_width=True):
        st.session_state.shots += 1
        st.rerun()

with col2:
    if st.button("🔄 Restart Game", use_container_width=True):
        st.session_state.score = 0
        st.session_state.shots = 0
        st.session_state.level = 1
        st.rerun()

st.subheader("🏆 Game Information")

st.write(f"Current shots: {st.session_state.shots}")

if st.session_state.shots == 1:
    st.success("Your golf game has started!")

if st.session_state.shots >= 5:
    st.info("Keep practicing to improve your golf skills!")

st.caption("Mini Golf Championship | Built with Streamlit + HTML + CSS + JavaScript")
