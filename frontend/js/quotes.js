function getToday() {
    return new Date().toDateString();
}

async function loadQuote() {
    const today = getToday();
    const saved = localStorage.getItem('dailyQuote');
    if (saved) {
        const parsed = JSON.parse(saved);
        if (parsed.date === today) {
            document.getElementById('quote-text').textContent = parsed.quote;
            return;
        }
    }
    try {
        const response = await fetch(`${API_BASE}/quotes/random`);
        const data = await response.json();
        document.getElementById('quote-text').textContent = data.quote;
        localStorage.setItem('dailyQuote', JSON.stringify({ date: today, quote: data.quote }));
    } catch (error) {
        console.error('Error loading quote:', error);
        document.getElementById('quote-text').textContent = 'Failed to load quote.';
    }
}

loadQuote();