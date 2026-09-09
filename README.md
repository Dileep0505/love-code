# ❤️ Love Birthday Surprise 🎂

A beautiful and interactive **Birthday Surprise Web App** built using **Python and Streamlit**.

This project is specially designed to create a fun and romantic birthday surprise with animations, love messages, balloons, snow effects, a love meter, and background music. 💕🎉

## 🌐 Live Demo

👉 **Live App:**
https://love-code-xrg9zshbeucd9ntdhw8cmt.streamlit.app/

---

## ✨ Features

* 🎂 Birthday surprise page
* ❤️ Personalized girlfriend name
* 💌 Romantic birthday messages
* 💖 Love notes
* 🎈 Balloon animation
* ❄️ Snow animation
* 🎁 Surprise button
* 📊 Animated Love Meter
* ❤️ Animated Love Counter
* 💕 Heart rain effect
* 🌹 Romantic final message
* 🎵 Background music
* ✨ Custom CSS animations
* 📱 Streamlit responsive interface

---

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **HTML**
* **CSS**
* **Python `time` module**
* **Python `random` module**

Streamlit allows Python developers to create interactive web applications without needing a separate frontend framework.

---

## 📂 Project Structure

```text
love-code/
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/love-code.git
```

### 2. Open the project

```bash
cd love-code
```

### 3. Install Streamlit

```bash
pip install streamlit
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📦 Requirements

Create a file called:

```text
requirements.txt
```

Put only:

```text
streamlit
```

### ⚠️ Important

Do **not** add these to `requirements.txt`:

```text
time
random
```

They are already included with Python, so they should only be imported inside `app.py`.

---

## 🎵 Background Music

The application includes background music using an online MP3 source.

The music is added to the Streamlit page using HTML:

```python
st.markdown(
    f"""
    <audio autoplay loop>
        <source src="{music_url}" type="audio/mp3">
    </audio>
    """,
    unsafe_allow_html=True,
)
```

Some browsers may block automatic audio playback. In that situation, an audio player can be displayed instead.

---

## ❤️ How the App Works

### Step 1 — Enter Name

The user enters their girlfriend's name.

### Step 2 — Love Messages

The application displays personalized romantic messages.

### Step 3 — Love Meter

The user can move the Love Meter and see the love percentage.

### Step 4 — Birthday Surprise

Click:

```text
🎁 Open Birthday Surprise 🎁
```

The application starts the birthday animation.

### Step 5 — Animations

The app displays:

* 🎈 Balloons
* ❄️ Snow
* ❤️ Hearts
* 💖 Love counter
* 🎉 Birthday messages

### Step 6 — Final Message

A personalized romantic birthday message is displayed at the end.

---

## 🎯 Project Purpose

The purpose of this project is to demonstrate how **Python and Streamlit** can be used to create an interactive and entertaining web application.

It can also be customized for:

* ❤️ Girlfriend birthday
* 💕 Boyfriend birthday
* 🎂 Friend birthday
* 🎉 Anniversary
* 💍 Proposal
* 💌 Valentine's Day
* 🌹 Special occasions

---

## 🔧 Future Improvements

Possible future features include:

* 📸 Add girlfriend's photo
* 🎵 Upload custom birthday song
* ⏰ Birthday countdown timer
* 💌 Animated love letter
* 🖼️ Photo slideshow
* 🎬 Video surprise
* 💕 More animations
* 🌹 Interactive memory timeline
* 🔐 Secret surprise message
* 📱 Better mobile design

---

## 👨‍💻 Author

**Dileep**

Built with ❤️ using Python and Streamlit.

---

## ❤️ Special Message

> Every line of code was written to create a small surprise for someone special. ❤️

### 🎂 Happy Birthday! 🎉

**Made with ❤️ + Python + Streamlit**
