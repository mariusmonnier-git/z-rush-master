document.addEventListener("DOMContentLoaded", () => {
    // 1. Charger les données JSON
    fetch('data.json')
        .then(response => response.json())
        .then(data => {
            setupGameInfo(data.game);
            setupCharacters(data.characters);
            setupMusic(data.music_playlist);
        })
        .catch(error => console.error("Erreur JSON:", error));

    // 2. Lancer les lucioles
    createFireflies();

    // 3. Initialiser le carrousel (petit délai pour être sûr que le CSS est appliqué)
    setTimeout(initCarousel, 100);
});

// --- EFFETS VISUELS (LUCIOLES) ---
function createFireflies() {
    const container = document.getElementById('fireflies-container');
    const fireflyCount = 20; // Nombre de particules

    for (let i = 0; i < fireflyCount; i++) {
        const firefly = document.createElement('div');
        firefly.className = 'firefly';
        
        // Position et timing aléatoires
        const x = Math.random() * 100;
        const delay = Math.random() * 10;
        const duration = 15 + Math.random() * 10;

        firefly.style.left = `${x}vw`;
        firefly.style.animationDelay = `${delay}s`;
        firefly.style.animationDuration = `${duration}s`;

        container.appendChild(firefly);
    }
}

// --- CHARGEMENT DU CONTENU ---
function setupGameInfo(game) {
    document.getElementById('game-subtitle').textContent = game.subtitle;
    document.getElementById('game-desc').innerHTML = game.description;
}

function setupCharacters(chars) {
    const container = document.getElementById('cards-container');
    chars.forEach(char => {
        const card = document.createElement('div');
        card.className = 'char-card';
        // Structure de la carte perso
        card.innerHTML = `
            <div class="char-img-container">
                <img src="${char.img}" alt="${char.name}">
            </div>
            <div class="char-info">
                <div class="char-header">
                    <h3>${char.name}</h3>
                    <span class="role-badge">${char.role}</span>
                </div>
                <p>${char.desc}</p>
            </div>
        `;
        container.appendChild(card);
    });
}

function setupMusic(playlist) {
    const container = document.getElementById('playlist-container');
    const audioPlayer = document.getElementById('audio-player');
    const titleLabel = document.getElementById('current-track-title');

    playlist.forEach((track, index) => {
        const btn = document.createElement('button');
        btn.className = 'track-btn';
        btn.innerHTML = `${track.title} <span>▶</span>`;
        
        btn.onclick = () => {
            audioPlayer.src = track.file;
            titleLabel.textContent = track.title;
            
            // Reset visuel des boutons
            document.querySelectorAll('.track-btn').forEach(b => {
                b.style.color = '#888';
                b.style.background = 'transparent';
                b.style.paddingLeft = '20px';
            });
            // Highlight bouton actif
            btn.style.color = '#fff';
            btn.style.background = '#1a1a1a';
            btn.style.paddingLeft = '30px';
            
            audioPlayer.play();
        };
        container.appendChild(btn);
    });
}

// --- LOGIQUE CARROUSEL ---
function initCarousel() {
    const track = document.querySelector('.carousel-track');
    if (!track) return;
    
    const slides = Array.from(track.children);
    if (slides.length === 0) return;

    // Récupérer la largeur d'un slide
    const slideWidth = slides[0].getBoundingClientRect().width;

    // Placer les slides les uns à côté des autres
    slides.forEach((slide, index) => {
        slide.style.left = slideWidth * index + 'px';
    });

    const moveToSlide = (track, currentSlide, targetSlide) => {
        track.style.transform = 'translateX(-' + targetSlide.style.left + ')';
        currentSlide.classList.remove('current-slide');
        targetSlide.classList.add('current-slide');
    };

    const nextButton = document.querySelector('.next-btn');
    const prevButton = document.querySelector('.prev-btn');

    // Clic Précédent
    prevButton.addEventListener('click', () => {
        const currentSlide = track.querySelector('.current-slide');
        const prevSlide = currentSlide.previousElementSibling;
        
        // Si on est au premier, on ne fait rien (ou on pourrait boucler)
        if (prevSlide) {
            moveToSlide(track, currentSlide, prevSlide);
        }
    });

    // Clic Suivant
    nextButton.addEventListener('click', () => {
        const currentSlide = track.querySelector('.current-slide');
        const nextSlide = currentSlide.nextElementSibling;
        
        if (nextSlide) {
            moveToSlide(track, currentSlide, nextSlide);
        }
    });
}
