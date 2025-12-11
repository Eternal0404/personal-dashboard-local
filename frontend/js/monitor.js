async function updateMonitor() {
    try {
        const response = await fetch(`${API_BASE}/system`);
        const data = await response.json();
        document.getElementById('cpu-bar').style.width = `${data.cpu}%`;
        document.getElementById('cpu-percent').textContent = `${data.cpu.toFixed(1)}%`;
        document.getElementById('ram-bar').style.width = `${data.ram}%`;
        document.getElementById('ram-percent').textContent = `${data.ram.toFixed(1)}%`;
        document.getElementById('disk-bar').style.width = `${data.disk}%`;
        document.getElementById('disk-percent').textContent = `${data.disk.toFixed(1)}%`;
    } catch (error) {
        console.error('Error updating monitor:', error);
        // Show offline or error
        document.getElementById('cpu-percent').textContent = 'N/A';
        document.getElementById('ram-percent').textContent = 'N/A';
        document.getElementById('disk-percent').textContent = 'N/A';
    }
}

updateMonitor();
setInterval(updateMonitor, 2000);