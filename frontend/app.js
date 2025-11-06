// Configuration
const API_URL = 'http://localhost:5001/api';

// Éléments DOM
const contentInput = document.getElementById('contentInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const charCount = document.getElementById('charCount');
const resultsSection = document.getElementById('resultsSection');
const loadingState = document.getElementById('loadingState');
const overallScore = document.getElementById('overallScore');
const innovationStatus = document.getElementById('innovationStatus');
const dimensionsContainer = document.getElementById('dimensionsContainer');
const recommendationsContainer = document.getElementById('recommendationsContainer');
const answersContainer = document.getElementById('answersContainer');

// Compteur de caractères
contentInput.addEventListener('input', () => {
    const count = contentInput.value.length;
    charCount.textContent = count.toLocaleString('fr-FR');
    
    // Active/désactive le bouton
    analyzeBtn.disabled = count < 10;
});

// Analyse au clic
analyzeBtn.addEventListener('click', () => {
    const content = contentInput.value.trim();
    
    if (content.length < 10) {
        alert('Veuillez saisir au moins 10 caractères');
        return;
    }
    
    analyzeContent(content);
});

// Analyse avec Enter (Ctrl/Cmd + Enter)
contentInput.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        analyzeBtn.click();
    }
});

// Fonction d'analyse
async function analyzeContent(content) {
    // Affiche le loading
    resultsSection.classList.add('hidden');
    loadingState.classList.remove('hidden');
    analyzeBtn.disabled = true;
    
    try {
        const response = await fetch(`${API_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ content })
        });
        
        if (!response.ok) {
            throw new Error(`Erreur HTTP: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }
        
        // Affiche les résultats
        displayResults(data);
        
    } catch (error) {
        console.error('Erreur:', error);
        alert(`Erreur lors de l'analyse: ${error.message}`);
    } finally {
        loadingState.classList.add('hidden');
        resultsSection.classList.remove('hidden');
        analyzeBtn.disabled = false;
    }
}

// Affiche les résultats
function displayResults(data) {
    // Score global
    const percentage = data.score.percentage;
    overallScore.querySelector('.score-value').textContent = `${percentage}%`;
    
    // Animation du cercle de score
    animateScoreCircle(percentage);
    
    // Statut d'innovation
    updateInnovationStatus(data.is_innovative, data.is_highly_innovative, percentage);
    
    // Dimensions
    displayDimensions(data.dimensions);
    
    // Recommandations
    displayRecommendations(data.recommendations);
    
    // Détails des réponses
    displayAnswers(data.answers);
}

// Anime le cercle de score
function animateScoreCircle(percentage) {
    const circle = overallScore;
    const circumference = 2 * Math.PI * 71; // rayon ~71px
    const offset = circumference - (percentage / 100) * circumference;
    
    // Animation CSS
    circle.style.setProperty('--percentage', percentage);
}

// Met à jour le statut d'innovation
function updateInnovationStatus(isInnovative, isHighlyInnovative, percentage) {
    const status = innovationStatus;
    status.className = 'status-badge';
    
    if (isHighlyInnovative) {
        status.classList.add('highly-innovative');
        status.innerHTML = `
            <span class="status-icon">✨</span>
            <span class="status-text">Solution hautement innovante</span>
        `;
    } else if (isInnovative) {
        status.classList.add('innovative');
        status.innerHTML = `
            <span class="status-icon">✓</span>
            <span class="status-text">Solution innovante</span>
        `;
    } else {
        status.classList.add('not-innovative');
        status.innerHTML = `
            <span class="status-icon">⚠</span>
            <span class="status-text">Solution peu innovante (${percentage.toFixed(1)}%)</span>
        `;
    }
}

// Affiche les dimensions
function displayDimensions(dimensions) {
    dimensionsContainer.innerHTML = '';
    
    const dimensionLabels = {
        'characteristics': 'Caractéristiques',
        'objectives': 'Objectifs',
        'operational_status': 'Avancement',
        'company_status': 'Entreprise'
    };
    
    const dimensionIcons = {
        'characteristics': '🔧',
        'objectives': '🎯',
        'operational_status': '⚙️',
        'company_status': '🏢'
    };
    
    for (const [dimId, dimData] of Object.entries(dimensions)) {
        const card = document.createElement('div');
        card.className = 'dimension-card';
        
        const percentage = dimData.percentage;
        const icon = dimensionIcons[dimId] || '📊';
        
        card.innerHTML = `
            <div class="dimension-header">
                <span class="dimension-title">${icon} ${dimData.label}</span>
                <span class="dimension-percentage">${percentage.toFixed(0)}%</span>
            </div>
            <div class="dimension-bar">
                <div class="dimension-bar-fill" style="width: ${percentage}%"></div>
            </div>
            <div style="margin-top: 0.5rem; font-size: 0.85rem; color: var(--text-light);">
                ${dimData.score.toFixed(1)} / ${dimData.max_score.toFixed(1)} points
            </div>
        `;
        
        dimensionsContainer.appendChild(card);
    }
}

// Affiche les recommandations
function displayRecommendations(recommendations) {
    recommendationsContainer.innerHTML = '';
    
    if (!recommendations || recommendations.length === 0) {
        recommendationsContainer.innerHTML = '<p style="color: var(--text-light);">Aucune recommandation disponible.</p>';
        return;
    }
    
    recommendations.forEach((rec, index) => {
        const item = document.createElement('div');
        item.className = 'recommendation-item';
        
        const icon = index === 0 ? '💡' : '→';
        
        item.innerHTML = `
            <span class="recommendation-icon">${icon}</span>
            <span class="recommendation-text">${rec}</span>
        `;
        
        recommendationsContainer.appendChild(item);
    });
}

// Affiche les détails des réponses
function displayAnswers(answers) {
    if (!answers) return;
    
    // Charge les questions pour avoir les libellés
    fetch(`${API_URL}/questions`)
        .then(res => res.json())
        .then(data => {
            if (data.success && data.questions) {
                const questionsMap = {};
                data.questions.forEach(q => {
                    questionsMap[q.id] = q.question;
                });
                
                answersContainer.innerHTML = '';
                
                for (const [questionId, answer] of Object.entries(answers)) {
                    const question = questionsMap[questionId] || questionId;
                    
                    const item = document.createElement('div');
                    item.className = 'answer-item';
                    
                    item.innerHTML = `
                        <span class="answer-question">${question}</span>
                        <span class="answer-badge ${answer}">${answer ? 'Oui' : 'Non'}</span>
                    `;
                    
                    answersContainer.appendChild(item);
                }
            }
        })
        .catch(err => {
            console.error('Erreur lors du chargement des questions:', err);
        });
}

// Toggle détails
function toggleDetails() {
    const content = document.getElementById('detailsContent');
    const icon = document.getElementById('collapseIcon');
    
    content.classList.toggle('hidden');
    icon.classList.toggle('rotated');
}

// Vérifie la connexion au serveur au chargement
window.addEventListener('load', async () => {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (!response.ok) {
            throw new Error('Serveur non disponible');
        }
    } catch (error) {
        console.warn('Serveur backend non disponible:', error);
        // Affiche un message d'avertissement
        const warning = document.createElement('div');
        warning.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: #fef3c7;
            color: #92400e;
            padding: 1rem 1.5rem;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            z-index: 1000;
            max-width: 300px;
        `;
        warning.innerHTML = `
            <strong>⚠️ Serveur non disponible</strong><br>
            Assurez-vous que le serveur backend est démarré (python backend/app.py)
        `;
        document.body.appendChild(warning);
        
        setTimeout(() => warning.remove(), 10000);
    }
});

