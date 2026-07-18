let currentMarkdown = '';

document.getElementById('generate-btn').addEventListener('click', async () => {
    const path = document.getElementById('path').value;
    const template = document.getElementById('template').value;
    const useAi = document.getElementById('use_ai').checked;

    const loading = document.getElementById('loading');
    const preview = document.getElementById('preview-content');

    loading.classList.remove('hidden');
    preview.innerHTML = '';

    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ path, template, use_ai })
        });

        const data = await response.json();

        if (response.ok) {
            currentMarkdown = data.readme;
            preview.innerHTML = marked.parse(data.readme);
        } else {
            preview.innerHTML = `<p style="color: #ff5555;">Error: ${data.error}</p>`;
        }
    } catch (err) {
        preview.innerHTML = `<p style="color: #ff5555;">Failed to connect to server.</p>`;
    } finally {
        loading.classList.add('hidden');
    }
});

document.getElementById('copy-btn').addEventListener('click', () => {
    if (currentMarkdown) {
        navigator.clipboard.writeText(currentMarkdown);
        alert('Copied to clipboard!');
    }
});
