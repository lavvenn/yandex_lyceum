function updateYear(serverYear, serverTimestamp) {
    const clientYear = new Date().getFullYear();
    const clientTimestamp = Date.now();
    
    const timeDiff = Math.abs(clientTimestamp - serverTimestamp) / (1000 * 60 * 60);
    
    let finalYear;
    
    if (timeDiff > 24) {
        finalYear = serverYear;
    } else {
        finalYear = clientYear;
    }
    
    document.getElementById('current-year').textContent = '© ' + finalYear;
}
