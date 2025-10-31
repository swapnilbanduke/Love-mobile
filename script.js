const questions = [
    "Do you love me?",
    "You really love me, right?",
    "Please say yes! �"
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
