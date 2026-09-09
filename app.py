import streamlit as st
import time
import random

st.set_page_config(
    page_title="Birthday Surprise ❤️",
    page_icon="🎂",
    layout="centered"
)

# Happy Birthday music + surprise sound
music_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3"
surprise_sound_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-6.mp3"

st.markdown(
    f"""
    <audio autoplay loop>
        <source src="{music_url}" type="audio/mp3">
    </audio>
    """,
    unsafe_allow_html=True,
)


def play_sound_effect(url):
    st.components.v1.html(
        f"""
        <audio autoplay>
            <source src="{url}" type="audio/mp3">
        </audio>
        <script>
            const audio = document.querySelector('audio[autoplay]');
            if (audio) {{
                audio.volume = 0.6;
                audio.play().catch(() => {{}});
            }}
        </script>
        """,
        height=0,
    )

# Custom CSS
st.markdown("""
<style>
.big-title {
    text-align:center;
    font-size:55px;
    color:#ff4b6e;
    font-weight:bold;
}

.love-text {
    text-align:center;
    font-size:25px;
    color:#ff1493;
}

.glow {
    color:#ff0066;
    text-align:center;
    animation: glow 1s ease-in-out infinite alternate;
}

@keyframes glow {
    from {
        text-shadow: 0 0 10px #ff4da6;
    }
    to {
        text-shadow: 0 0 25px #ff0066;
    }
}

.heart {
    text-align:center;
    font-size:40px;
    animation: pulse 1s infinite;
}

@keyframes pulse {
    0% {transform: scale(1);}
    50% {transform: scale(1.3);}
    100% {transform: scale(1);}
}

body {
    background: linear-gradient(to right, #ffe6f0, #fff0f5);
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<p class="big-title">🎂 Happy Birthday My Love ❤️</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<h2 class="glow">💕 A Special Surprise Just For You 💕</h2>',
    unsafe_allow_html=True
)

st.balloons()

# Name Input
name = st.text_input("❤️ Enter Her Beautiful Name ❤️")

if name:

    st.markdown(
        f'<p class="love-text">Dear {name}, You Are The Best Thing That Ever Happened To Me ❤️</p>',
        unsafe_allow_html=True
    )

    st.write("---")

    st.subheader("💌 10 Reasons Why I Love You")

    reasons = [
        "❤️ Your beautiful smile",
        "💕 Your caring nature",
        "💖 Your kindness",
        "💘 Your support",
        "🌹 Your honesty",
        "🥰 Your cute laugh",
        "💝 Your positive energy",
        "💓 Your understanding",
        "💞 Your beautiful heart",
        "❤️ Everything about you"
    ]

    for reason in reasons:
        st.success(reason)
        time.sleep(0.1)

    st.write("---")

    # Love Meter
    st.subheader("❤️ Love Meter ❤️")

    love = st.slider("Move The Love Meter", 0, 100, 100)

    if love >= 90:
        st.success("💖 Infinite Love Detected 💖")

    st.write("---")

    # Countdown Animation
    if st.button("🎁 Open Birthday Surprise 🎁"):

        play_sound_effect(surprise_sound_url)
        st.balloons()

        st.subheader("⏳ Preparing Your Surprise...")

        progress = st.progress(0)

        for i in range(101):
            time.sleep(0.03)
            progress.progress(i)

        st.success("🎉 Surprise Unlocked 🎉")

        st.snow()

        st.markdown(f"""
        # ❤️ Dear {name} ❤️

        Happy Birthday To The Most Amazing Girl In The World!

        Today Is All About You.

        May Your Life Be Filled With:
        - Happiness 😊
        - Success 🏆
        - Health 🌹
        - Smiles 😄
        - Love ❤️

        Thank You For Being Part Of My Life.

        Every Moment With You Is Special.

        You Make My World Brighter Every Day.

        I Am Lucky To Have You In My Life.

        ❤️ Happy Birthday My Queen ❤️

        🎂🎉🎁🌹💖💕💘🥰
        """)

        st.write("---")

        # Animated Love Counter
        counter = st.empty()

        for i in range(101):
            counter.metric("❤️ Love Level ❤️", f"{i}%")
            time.sleep(0.03)

        st.success("∞ LOVE LOADED SUCCESSFULLY ❤️")

        st.write("---")

        # Heart Rain
        hearts = ""

        for _ in range(300):
            hearts += random.choice([
                "❤️", "💖", "💕", "💘",
                "💝", "💞", "💓", "🥰"
            ])

        st.markdown(hearts)

        st.write("---")

        # Final Message
        st.markdown("""
        ## 🌹 Final Message 🌹

        "No Matter How Many Birthdays Come And Go,
        My Love For You Will Always Keep Growing."

        ❤️ Forever Yours ❤️
        """)

st.write("---")
st.caption("Made With Endless Love ❤️ Using Streamlit")