document.addEventListener('DOMContentLoaded', () => {
    console.log("🔥 1/3 Serralheria App carregado.");

    // --- Filtros da Galeria ---
    const filterBtns = document.querySelectorAll('.filter-btn');
    const galleryCards = document.querySelectorAll('.gallery-card');

    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            filterBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const filter = btn.getAttribute('data-filter');

            galleryCards.forEach(card => {
                const category = card.getAttribute('data-category');
                if (filter === 'todos' || category === filter) {
                    card.style.display = 'block';
                    card.style.animation = 'fadeIn 0.4s ease forwards';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });

    // --- Lightbox da Galeria ---
    const lightbox = document.getElementById('lightboxModal');
    const lightboxImg = document.getElementById('lightboxImg');
    const lightboxTitle = document.getElementById('lightboxTitle');
    const lightboxDesc = document.getElementById('lightboxDesc');
    const lightboxClose = document.getElementById('lightboxClose');

    galleryCards.forEach(card => {
        card.addEventListener('click', () => {
            const imgSrc = card.querySelector('img').src;
            const title = card.querySelector('.gallery-info h4').innerText;
            const desc = card.querySelector('.gallery-info p').innerText;

            lightboxImg.src = imgSrc;
            lightboxTitle.innerText = title;
            lightboxDesc.innerText = desc;
            lightbox.classList.add('active');
        });
    });

    if (lightboxClose) {
        lightboxClose.addEventListener('click', () => {
            lightbox.classList.remove('active');
        });
    }

    if (lightbox) {
        lightbox.addEventListener('click', (e) => {
            if (e.target === lightbox) {
                lightbox.classList.remove('active');
            }
        });
    }

    // --- Form de Orçamento WhatsApp ---
    const quoteForm = document.getElementById('quoteForm');
    if (quoteForm) {
        quoteForm.addEventListener('submit', (e) => {
            e.preventDefault();

            const nome = document.getElementById('nome').value;
            const telefone = document.getElementById('telefone').value;
            const servico = document.getElementById('servico').value;
            const mensagem = document.getElementById('mensagem').value;

            // Formatar mensagem para WhatsApp
            const textoWhatsApp = 
                `*SOLICITAÇÃO DE ORÇAMENTO - 1/3 SERRALHERIA*\n\n` +
                `👤 *Nome:* ${nome}\n` +
                `📞 *Telefone:* ${telefone}\n` +
                `⚒️ *Serviço:* ${servico}\n` +
                `📝 *Detalhes:* ${mensagem}\n\n` +
                `Local: Arraial d'Ajuda / Região`;

            const url = `https://wa.me/5573988124124?text=${encodeURIComponent(textoWhatsApp)}`;
            
            // Redirecionar para WhatsApp
            window.open(url, '_blank');
        });
    }
});
