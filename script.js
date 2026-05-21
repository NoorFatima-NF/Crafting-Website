const menuToggle = document.getElementById('menuToggle');
const mainNav = document.getElementById('mainNav');

menuToggle?.addEventListener('click', () => {
  mainNav.classList.toggle('open');
});

const topSearchForm = document.querySelector('.top-search');
const searchNotice = document.querySelector('.search-results-message');

if (topSearchForm) {
  const searchInput = topSearchForm.querySelector('input[name="q"]');

  const updateSearchResults = (query) => {
    const normalized = query.trim().toLowerCase();
    const cards = Array.from(document.querySelectorAll('.product-card, .category-card'));
    let matchCount = 0;

    cards.forEach((card) => {
      const text = card.textContent.toLowerCase();
      const isMatch = !normalized || text.includes(normalized);
      card.style.display = isMatch ? '' : 'none';
      if (isMatch) {
        matchCount += 1;
      }
    });

    if (!searchNotice) return;

    if (!normalized) {
      searchNotice.textContent = '';
      return;
    }

    searchNotice.textContent = matchCount
      ? `Showing ${matchCount} result${matchCount === 1 ? '' : 's'} for "${query.trim()}".`
      : `No products found for "${query.trim()}".`;
  };

  topSearchForm.addEventListener('submit', (event) => {
    event.preventDefault();
    updateSearchResults(searchInput.value);
  });

  searchInput.addEventListener('input', () => {
    if (!searchInput.value.trim()) {
      updateSearchResults('');
    }
  });
}
