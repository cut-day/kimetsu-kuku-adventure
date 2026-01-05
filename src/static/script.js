// 鬼滅の刃の九九な冒険 - JavaScript

class KimetsuKukuGame {
    constructor() {
        this.currentQuestion = null;
        this.username = '';
        this.score = 0;
        this.totalQuestions = 0;
        this.musicPlaying = false;
        
        this.initializeElements();
        this.bindEvents();
        this.initializeMusic();
    }
    
    initializeElements() {
        // スクリーン要素
        this.startScreen = document.getElementById('start-screen');
        this.gameScreen = document.getElementById('game-screen');
        
        // スタート画面要素
        this.usernameInput = document.getElementById('username');
        this.startBtn = document.getElementById('start-btn');
        
        // ゲーム画面要素
        this.playerNameEl = document.getElementById('player-name');
        this.scoreEl = document.getElementById('score');
        this.totalQuestionsEl = document.getElementById('total-questions');
        this.characterNameEl = document.getElementById('character-name');
        this.characterImageEl = document.getElementById('character-image');
        this.questionTextEl = document.getElementById('question-text');
        this.answerInput = document.getElementById('answer-input');
        this.submitBtn = document.getElementById('submit-btn');
        this.feedbackSection = document.getElementById('feedback-section');
        this.feedbackTextEl = document.getElementById('feedback-text');
        this.nextBtn = document.getElementById('next-btn');
        
        // 音楽要素
        this.musicToggleBtn = document.getElementById('music-toggle');
        this.backgroundMusic = document.getElementById('background-music');
    }
    
    bindEvents() {
        this.startBtn.addEventListener('click', () => this.startGame());
        this.submitBtn.addEventListener('click', () => this.submitAnswer());
        this.nextBtn.addEventListener('click', () => this.getNewQuestion());
        this.musicToggleBtn.addEventListener('click', () => this.toggleMusic());
        
        // Enterキーでの送信
        this.usernameInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.startGame();
        });
        
        this.answerInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.submitAnswer();
        });
    }
    
    initializeMusic() {
        this.backgroundMusic.volume = 0.3; // 音量を30%に設定
    }
    
    toggleMusic() {
        if (this.musicPlaying) {
            this.backgroundMusic.pause();
            this.musicToggleBtn.textContent = '🎵 音楽ON';
            this.musicToggleBtn.classList.remove('playing');
            this.musicPlaying = false;
        } else {
            this.backgroundMusic.play().catch(e => {
                console.log('音楽の再生に失敗しました:', e);
            });
            this.musicToggleBtn.textContent = '🔇 音楽OFF';
            this.musicToggleBtn.classList.add('playing');
            this.musicPlaying = true;
        }
    }
    
    async startGame() {
        const username = this.usernameInput.value.trim();
        if (!username) {
            alert('名前を入力してください！');
            return;
        }
        
        try {
            const response = await fetch('/api/game/start', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ username })
            });
            
            if (response.ok) {
                const data = await response.json();
                this.username = username;
                this.switchScreen('game');
                this.updateGameState(data);
            }
        } catch (error) {
            console.error('ゲーム開始エラー:', error);
            alert('ゲームの開始に失敗しました。もう一度お試しください。');
        }
    }
    
    async submitAnswer() {
        const answer = this.answerInput.value.trim();
        if (!answer) {
            alert('答えを入力してください！');
            return;
        }
        
        // ボタンを無効化
        this.answerInput.disabled = true;
        this.submitBtn.disabled = true;
        
        try {
            const response = await fetch('/api/game/answer', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ answer })
            });
            
            if (response.ok) {
                const data = await response.json();
                this.showFeedback(data);
            }
        } catch (error) {
            console.error('答えの送信エラー:', error);
            alert('答えの送信に失敗しました。もう一度お試しください。');
            this.answerInput.disabled = false;
            this.submitBtn.disabled = false;
        }
    }
    
    async getNewQuestion() {
        try {
            const response = await fetch('/api/game/question');
            
            if (response.ok) {
                const data = await response.json();
                this.feedbackSection.classList.add('hidden');
                this.updateGameState(data);
            }
        } catch (error) {
            console.error('問題取得エラー:', error);
            alert('問題の取得に失敗しました。もう一度お試しください。');
        }
    }
    
    updateGameState(data) {
        if (data.question) {
            this.questionTextEl.textContent = data.question;
        }
        
        if (data.character) {
            this.characterNameEl.textContent = data.character;
        }
        
        if (data.character_image) {
            this.characterImageEl.src = data.character_image;
            this.characterImageEl.style.display = 'block';
            // 画像変更時のアニメーション
            this.characterImageEl.style.animation = 'none';
            setTimeout(() => {
                this.characterImageEl.style.animation = 'characterAppear 0.6s ease-in-out';
            }, 10);
        }
        
        if (data.username) {
            this.playerNameEl.textContent = data.username;
        }
        
        if (data.score !== undefined) {
            this.scoreEl.textContent = data.score;
        }
        
        if (data.total_questions !== undefined) {
            this.totalQuestionsEl.textContent = data.total_questions;
        }
        
        // 入力フィールドをリセット
        this.answerInput.value = '';
        this.answerInput.disabled = false;
        this.submitBtn.disabled = false;
        this.answerInput.focus();
    }
    
    showFeedback(data) {
        this.feedbackTextEl.textContent = data.feedback;
        this.feedbackSection.classList.remove('hidden');
        
        // スコアを更新
        if (data.score !== undefined) {
            this.scoreEl.textContent = data.score;
        }
        
        if (data.total_questions !== undefined) {
            this.totalQuestionsEl.textContent = data.total_questions;
        }
        
        // フィードバックの背景色を変更
        if (data.is_correct) {
            this.feedbackSection.style.background = 'linear-gradient(135deg, #90ee90, #98fb98)';
            this.feedbackSection.style.borderColor = '#006400';
        } else {
            this.feedbackSection.style.background = 'linear-gradient(135deg, #ffb6c1, #ffc0cb)';
            this.feedbackSection.style.borderColor = '#8b0000';
            this.feedbackTextEl.innerHTML = data.feedback + '<br><small>正解: ' + data.correct_answer + '</small>';
        }
    }
    
    switchScreen(screenName) {
        this.startScreen.classList.remove('active');
        this.gameScreen.classList.remove('active');
        
        if (screenName === 'start') {
            this.startScreen.classList.add('active');
        } else if (screenName === 'game') {
            this.gameScreen.classList.add('active');
        }
    }
}

// ゲームを初期化
document.addEventListener('DOMContentLoaded', () => {
    new KimetsuKukuGame();
});
