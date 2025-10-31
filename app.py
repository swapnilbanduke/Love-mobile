import streamlit as st
import streamlit.components.v1 as components

# Set page config
st.set_page_config(
    page_title="Do You Love Me? ❤️",
    page_icon="❤️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit default menu and footer
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# Embedded HTML with CSS and JS
full_html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Arial', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            height: 100vh;
            width: 100vw;
            display: flex;
            justify-content: center;
            align-items: center;
            overflow: hidden;
            margin: 0;
            padding: 0;
        }

        .container {
            text-align: center;
            background: white;
            padding: 60px 80px;
            border-radius: 30px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            position: relative;
            max-width: 90vw;
        }

        @media (max-width: 768px) {
            .container {
                padding: 40px 30px;
                border-radius: 20px;
            }
        }

        h1 {
            font-size: 2.5rem;
            color: #333;
            margin-bottom: 40px;
            animation: fadeIn 0.5s ease-in;
        }

        @media (max-width: 768px) {
            h1 {
                font-size: 1.8rem;
                margin-bottom: 30px;
            }
        }

        .buttons {
            display: flex;
            gap: 30px;
            justify-content: center;
            align-items: center;
            position: relative;
            min-height: 80px;
            width: 100%;
        }

        .btn {
            padding: 15px 40px;
            font-size: 1.2rem;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: bold;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        }

        @media (max-width: 768px) {
            .btn {
                padding: 12px 30px;
                font-size: 1rem;
            }
        }

        .yes-btn {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
        }

        .yes-btn:hover {
            transform: scale(1.1);
            box-shadow: 0 6px 20px rgba(245, 87, 108, 0.4);
        }

        .yes-btn:active {
            transform: scale(1.05);
        }

        .no-btn {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            position: relative;
            transition: all 0.2s ease;
        }

        .no-btn:hover {
            box-shadow: 0 6px 20px rgba(0, 242, 254, 0.4);
        }

        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .celebration {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(135deg, #ff6b9d 0%, #c06c84 50%, #6c5b7b 100%);
            display: none;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            z-index: 1000;
            animation: gradientShift 3s ease infinite;
        }

        @keyframes gradientShift {
            0%, 100% {
                background: linear-gradient(135deg, #ff6b9d 0%, #c06c84 50%, #6c5b7b 100%);
            }
            50% {
                background: linear-gradient(135deg, #f093fb 0%, #f5576c 50%, #ff6b9d 100%);
            }
        }

        .celebration.active {
            display: flex;
        }

        .celebration h1 {
            color: white;
            font-size: 4rem;
            text-align: center;
            animation: heartbeat 1.5s ease-in-out infinite;
            text-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
            padding: 0 20px;
        }

        .celebration-subtitle {
            color: rgba(255, 255, 255, 0.95);
            font-size: 1.5rem;
            margin-top: 20px;
            animation: fadeInUp 1s ease-in-out;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
        }

        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @media (max-width: 768px) {
            .celebration h1 {
                font-size: 2.5rem;
            }
            
            .celebration-subtitle {
                font-size: 1.2rem;
            }
        }

        @keyframes heartbeat {
            0%, 100% {
                transform: scale(1);
            }
            50% {
                transform: scale(1.1);
            }
        }

        .footer {
            position: fixed;
            bottom: 20px;
            left: 50%;
            transform: translateX(-50%);
            color: rgba(255, 255, 255, 0.8);
            font-size: 0.9rem;
            font-weight: 500;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
            z-index: 100;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1 id="question">Do you love me?</h1>
        <div class="buttons">
            <button id="yesBtn" class="btn yes-btn">Yes ❤️</button>
            <button id="noBtn" class="btn no-btn">No</button>
        </div>
    </div>
    <footer class="footer">Made by Swapnil</footer>
    
    <script>
        const questions = [
            "Do you love me?",
            "You really love me, right?",
            "Please say yes! 💕"
        ];

        let currentQuestion = 0;
        let runAwayEnabled = false;

        const questionEl = document.getElementById('question');
        const yesBtn = document.getElementById('yesBtn');
        const noBtn = document.getElementById('noBtn');

        // Handle YES button click
        yesBtn.addEventListener('click', () => {
            // Create celebration overlay
            const celebration = document.createElement('div');
            celebration.className = 'celebration active';
            celebration.innerHTML = `
                <h1>I love you too! ❤️💕</h1>
                <p class="celebration-subtitle">You make my world beautiful! ✨</p>
            `;
            document.body.appendChild(celebration);
            
            // Add confetti effect (optional - using emojis)
            setTimeout(() => {
                createHearts();
                createSparkles();
            }, 100);
        });

        // Handle NO button click
        noBtn.addEventListener('click', () => {
            currentQuestion++;
            
            if (currentQuestion === 1) {
                // After second question (index 1), enable the run away feature
                runAwayEnabled = true;
            }
            
            if (currentQuestion < questions.length) {
                questionEl.textContent = questions[currentQuestion];
                questionEl.style.animation = 'none';
                setTimeout(() => {
                    questionEl.style.animation = 'fadeIn 0.5s ease-in';
                }, 10);
            } else {
                // Loop back to last question
                currentQuestion = questions.length - 1;
                questionEl.textContent = questions[currentQuestion];
            }
        });

        // Make NO button run away on hover (after second question)
        noBtn.addEventListener('mouseenter', () => {
            if (runAwayEnabled) {
                moveButton();
            }
        });

        function moveButton() {
            const container = document.querySelector('.container');
            const containerRect = container.getBoundingClientRect();
            const btnRect = noBtn.getBoundingClientRect();
            
            // Calculate maximum positions within the container
            const maxX = window.innerWidth - btnRect.width - 50;
            const maxY = window.innerHeight - btnRect.height - 50;
            
            // Generate random position
            const randomX = Math.random() * maxX;
            const randomY = Math.random() * maxY;
            
            // Apply new position
            noBtn.style.position = 'fixed';
            noBtn.style.left = randomX + 'px';
            noBtn.style.top = randomY + 'px';
        }

        function createHearts() {
            const hearts = ['❤️', '💕', '💖', '💗', '💓', '💝'];
            
            for (let i = 0; i < 50; i++) {
                setTimeout(() => {
                    const heart = document.createElement('div');
                    heart.textContent = hearts[Math.floor(Math.random() * hearts.length)];
                    heart.style.position = 'fixed';
                    heart.style.left = Math.random() * window.innerWidth + 'px';
                    heart.style.top = '-50px';
                    heart.style.fontSize = (Math.random() * 40 + 25) + 'px';
                    heart.style.zIndex = '1001';
                    heart.style.animation = 'fall 4s linear';
                    heart.style.opacity = '0.9';
                    document.body.appendChild(heart);
                    
                    setTimeout(() => heart.remove(), 4000);
                }, i * 80);
            }
            
            // Add CSS for falling animation
            if (!document.getElementById('heartAnimation')) {
                const style = document.createElement('style');
                style.id = 'heartAnimation';
                style.textContent = `
                    @keyframes fall {
                        to {
                            top: 110vh;
                            transform: rotate(360deg);
                        }
                    }
                    @keyframes sparkle {
                        0%, 100% {
                            opacity: 0;
                            transform: scale(0);
                        }
                        50% {
                            opacity: 1;
                            transform: scale(1);
                        }
                    }
                `;
                document.head.appendChild(style);
            }
        }

        function createSparkles() {
            const sparkles = ['✨', '⭐', '🌟', '💫'];
            
            for (let i = 0; i < 30; i++) {
                setTimeout(() => {
                    const sparkle = document.createElement('div');
                    sparkle.textContent = sparkles[Math.floor(Math.random() * sparkles.length)];
                    sparkle.style.position = 'fixed';
                    sparkle.style.left = Math.random() * window.innerWidth + 'px';
                    sparkle.style.top = Math.random() * window.innerHeight + 'px';
                    sparkle.style.fontSize = (Math.random() * 25 + 15) + 'px';
                    sparkle.style.zIndex = '1002';
                    sparkle.style.animation = 'sparkle 1.5s ease-in-out';
                    sparkle.style.pointerEvents = 'none';
                    document.body.appendChild(sparkle);
                    
                    setTimeout(() => sparkle.remove(), 1500);
                }, i * 150);
            }
        }
    </script>
</body>
</html>
"""

# Display the component
components.html(full_html, height=800, scrolling=False)
