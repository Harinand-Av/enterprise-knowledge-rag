let docs = [];
const table = document.getElementById('kb-table');
const searchInput = document.getElementById('kb-search');
const refreshBtn = document.getElementById('kb-refresh');

function renderTable(list) {
    table.innerHTML = '';

    if (!list.length) {
        table.innerHTML = '<tr><td colspan="4" class="muted">No documents found.</td></tr>';
        return;
    }

    list.forEach(doc => {
        const row = document.createElement('tr');
        const statusClass = (doc.status || '').toLowerCase() === 'indexed' ? 'badge-success' : 'badge-danger';

        row.innerHTML = `
            <td>${doc.name}</td>
            <td>${doc.chunks}</td>
            <td>${doc.indexed_on}</td>
            <td><span class="badge ${statusClass}">${doc.status}</span></td>
        `;

        table.appendChild(row);
    });
}

function loadData() {
    fetch('/knowledge-data')
        .then(res => res.json())
        .then(data => {
            docs = data || [];
            renderTable(docs);
        });
}

// Search / filter
searchInput.addEventListener('input', (e) => {
    const q = (e.target.value || '').toLowerCase();
    const filtered = docs.filter(d => (d.name || '').toLowerCase().includes(q) || (d.status || '').toLowerCase().includes(q));
    renderTable(filtered);
});

// Refresh
refreshBtn.addEventListener('click', () => loadData());

// Initial load
loadData();
