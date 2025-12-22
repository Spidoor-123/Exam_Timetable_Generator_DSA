document.addEventListener('DOMContentLoaded', () => {
    // --- Handle File Input UI ---
    const batchesFileInput = document.getElementById('batches-file');
    const coursesFileInput = document.getElementById('courses-file');
    const batchesFileName = document.getElementById('batches-file-name');
    const coursesFileName = document.getElementById('courses-file-name');

    batchesFileInput.addEventListener('change', () => {
        batchesFileName.textContent = batchesFileInput.files.length > 0 ? batchesFileInput.files[0].name : 'No file chosen';
    });
    coursesFileInput.addEventListener('change', () => {
        coursesFileName.textContent = coursesFileInput.files.length > 0 ? coursesFileInput.files[0].name : 'No file chosen';
    });

    // --- Handle Form Submission ---
    document.getElementById('upload-form').addEventListener('submit', async (event) => {
        event.preventDefault();
        const formData = new FormData(event.target);
        const loadingDiv = document.getElementById('loading');
        const resultsContainer = document.getElementById('results-container');
        const errorDiv = document.getElementById('error-message');
        const table = document.getElementById('timetable-table');

        loadingDiv.classList.remove('hidden');
        resultsContainer.classList.add('hidden');
        errorDiv.classList.add('hidden');
        table.innerHTML = '';

        try {
            const response = await fetch('/generate', { method: 'POST', body: formData });
            const result = await response.json();
            if (!response.ok) throw new Error(result.error);
            displayTimetable(result);
            resultsContainer.classList.remove('hidden');
        } catch (error) {
            errorDiv.textContent = `Error: ${error.message}`;
            errorDiv.classList.remove('hidden');
        } finally {
            loadingDiv.classList.add('hidden');
        }
    });
});

function displayTimetable(data) {
    const table = document.getElementById('timetable-table');
    const { grid, batches, slots, course_names } = data;

    // --- Create Table Header ---
    const thead = document.createElement('thead');
    let headerRow = '<tr><th>DATE & DAY</th>';
    batches.forEach(batch => {
        headerRow += `<th>${batch}</th>`;
    });
    headerRow += '</tr>';
    thead.innerHTML = headerRow;
    table.appendChild(thead);

    // --- Create Table Body ---
    const tbody = document.createElement('tbody');
    slots.forEach(slot => {
        let rowHtml = `<tr><td>${slot.replace(' ', '<br>')}</td>`;
        batches.forEach(batch => {
            const courseCode = grid[slot][batch];
            if (courseCode) {
                const courseName = course_names[courseCode] || 'Unknown Course';
                rowHtml += `<td><div class="course-code">${courseCode}</div><div class="course-name">${courseName}</div></td>`;
            } else {
                rowHtml += '<td>***</td>';
            }
        });
        rowHtml += '</tr>';
        tbody.innerHTML += rowHtml;
    });
    table.appendChild(tbody);
}