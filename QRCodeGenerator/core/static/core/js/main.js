document.addEventListener('DOMContentLoaded', () => {
    // Theme Toggle
    const themeToggle = document.getElementById('theme-toggle');
    const root = document.documentElement;
    const body = document.body;
    
    // Check saved theme or default to light
    const savedTheme = localStorage.getItem('theme') || 'light';
    root.setAttribute('data-theme', savedTheme);
    updateThemeIcon(savedTheme);

    themeToggle.addEventListener('click', () => {
        const currentTheme = root.getAttribute('data-theme');
        const newTheme = currentTheme === 'light' ? 'dark' : 'light';
        root.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
        updateThemeIcon(newTheme);
    });

    function updateThemeIcon(theme) {
        const icon = themeToggle.querySelector('i');
        if (theme === 'dark') {
            icon.classList.remove('fa-moon');
            icon.classList.add('fa-sun');
        } else {
            icon.classList.remove('fa-sun');
            icon.classList.add('fa-moon');
        }
    }

    // QR Code Generation
    const qrForm = document.getElementById('qr-form');
    const generateBtn = document.getElementById('generate-btn');
    const qrPreview = document.getElementById('qr-preview');
    const placeholderQr = document.getElementById('placeholder-qr');
    const previewActions = document.getElementById('preview-actions');
    const downloadBtn = document.getElementById('download-btn');

    qrForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const formData = new FormData(qrForm);
        generateBtn.disabled = true;
        generateBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Generating...';

        try {
            const response = await fetch('/generate/', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-CSRFToken': formData.get('csrfmiddlewaretoken')
                }
            });

            const data = await response.json();

            if (data.image_data) {
                qrPreview.src = `data:image/png;base64,${data.image_data}`;
                qrPreview.classList.remove('hidden');
                placeholderQr.classList.add('hidden');
                previewActions.classList.remove('hidden');
                downloadBtn.href = data.download_url;
                
                // Scroll to preview on mobile
                if (window.innerWidth < 768) {
                    qrPreview.scrollIntoView({ behavior: 'smooth' });
                }
            } else if (data.error) {
                alert('Error: ' + data.error);
            }
        } catch (error) {
            console.error('Error generating QR code:', error);
            alert('An unexpected error occurred. Please try again.');
        } finally {
            generateBtn.disabled = false;
            generateBtn.innerHTML = '<i class="fa-solid fa-wand-magic-sparkles"></i> Generate QR Code';
        }
    });

    // Real-time preview (optional enhancement)
    // You could call the generate function on input change with a debounce
});
