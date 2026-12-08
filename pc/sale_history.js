const total = [...document.querySelectorAll('.filter-title-clickable')]
  .reduce((sum, el) => {
    const match = el.textContent.match(/For:\s*(\d+)/);
    return sum + (match ? Number(match[1]) : 0);
  }, 0);

console.log("total sales", total);