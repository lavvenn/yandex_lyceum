document.addEventListener('DOMContentLoaded', function() {
    const serverYear = {% now "Y" %};
    const serverTimestamp = {% now "U" %} * 1000; // Конвертируем в миллисекунды для JS
    
    const clientYear = new Date().getFullYear();
    const clientTimestamp = Date.now();
    
    // Разница во времени в часах
    const timeDiff = Math.abs(clientTimestamp - serverTimestamp) / (1000 * 60 * 60);
    
    let finalYear;
    
    if (timeDiff > 24) {
        // Если разница больше 24 часов, доверяем серверу
        finalYear = serverYear;
    } else {
        // Иначе используем клиентский год
        finalYear = clientYear;
    }
    
    document.getElementById('current-year').textContent = '© ' + finalYear;
});