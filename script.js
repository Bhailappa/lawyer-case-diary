// Function to fetch cases from API
async function fetchCases(type) {
    const response = await fetch(`/cases?type=${type}`);
    if (!response.ok) {
        throw new Error('Failed to fetch cases');
    }
    return await response.json();
}

// Function to add case via API
async function addCase(caseData) {
    const response = await fetch('/cases', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(caseData)
    });
    if (!response.ok) {
        throw new Error('Failed to add case');
    }
    return await response.json();
}

// Function to render table
function renderTable(cases, tbodyId) {
    const tbody = document.getElementById(tbodyId);
    tbody.innerHTML = '';
    cases.forEach((caseItem, index) => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${index + 1}</td>
            <td>${caseItem.parties}</td>
            <td>${caseItem.case_no}</td>
            <td>${caseItem.next_date}</td>
            <td>${caseItem.action}</td>
        `;
        tbody.appendChild(row);
    });
}

// Load and render tables
async function loadTables() {
    try {
        const currentCases = await fetchCases('current');
        const newCases = await fetchCases('new');
        renderTable(currentCases, 'current-cases-body');
        renderTable(newCases, 'new-cases-body');
    } catch (error) {
        console.error('Error loading cases:', error);
    }
}

// Handle form submission
document.getElementById('add-case-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const parties = document.getElementById('parties-name').value;
    const caseNo = document.getElementById('case-no').value;
    const nextDate = document.getElementById('next-date').value;
    const action = document.getElementById('action').value;
    const caseType = document.getElementById('case-type').value;

    const newCase = { parties, case_no: caseNo, next_date: nextDate, action, case_type: caseType };

    try {
        await addCase(newCase);
        // Reload tables
        await loadTables();
        // Reset form
        this.reset();
    } catch (error) {
        console.error('Error adding case:', error);
        alert('Failed to add case');
    }
});

// Load tables on page load
loadTables();