// ITSSS Dashboard Script
const TIME_ELEMENT = document.getElementById('current-time');
const LOG_CONTAINER = document.getElementById('log-container');
const THREAT_SCORE = document.getElementById('threat-score-value');
const THREAT_LEVEL = document.getElementById('threat-level-value');
const THREAT_LEVEL_CONTAINER = document.querySelector('.threat-level');

// Initial seed logs
const initialLogs = [
    { type: 'NORMAL', msg: 'SYSTEM OPTIMAL', colorClass: 'log-normal' },
    { type: 'WARNING', msg: 'PERSON DETECTED IN SECTOR 7G', colorClass: 'log-warning' },
    { type: 'MOTION', msg: 'MOVEMENT TRACKED: X:240 Y:120', colorClass: 'log-motion' },
    { type: 'OBJECT', msg: 'BACKPACK IDENTIFIED', colorClass: 'log-motion' },
    { type: 'SYSTEM', msg: 'CALIBRATING SENSORS', colorClass: 'log-system' },
    { type: 'DANGER', msg: 'ALERT LEVEL: WARNING', colorClass: 'log-danger' }
];

// Helper to format time
function getFormattedTime() {
    const now = new Date();
    return now.toTimeString().split(' ')[0]; // HH:MM:SS
}

// Update Top Bar Clock
function updateClock() {
    TIME_ELEMENT.innerText = getFormattedTime();
}

// Add a log entry
function addLogEntry(type, msg, colorClass, prepend = true) {
    const logEl = document.createElement('div');
    logEl.className = `log-entry ${colorClass}`;
    
    const timeSpan = document.createElement('span');
    timeSpan.className = 'log-time';
    timeSpan.innerText = `[${getFormattedTime()}]`;

    const msgSpan = document.createElement('span');
    msgSpan.className = 'log-msg';
    msgSpan.innerText = msg;

    logEl.appendChild(timeSpan);
    logEl.appendChild(msgSpan);

    if (prepend) {
        LOG_CONTAINER.prepend(logEl);
    } else {
        LOG_CONTAINER.appendChild(logEl);
    }

    // Keep log count manageable
    if (LOG_CONTAINER.children.length > 50) {
        LOG_CONTAINER.removeChild(LOG_CONTAINER.lastChild);
    }
}

// Initialize logs
function initLogs() {
    initialLogs.reverse().forEach(log => {
        addLogEntry(log.type, log.msg, log.colorClass, false);
    });
}

// Simulate random SOC activity
function simulateActivity() {
    // Fluctuating Threat Score
    setInterval(() => {
        let currentScore = parseFloat(THREAT_SCORE.innerText);
        const change = (Math.random() * 2 - 1).toFixed(1);
        let newScore = currentScore + parseFloat(change);
        
        // Boundaries
        if (newScore < 5) newScore = 5.2;
        if (newScore > 85) newScore = 84.7;
        
        THREAT_SCORE.innerText = newScore.toFixed(1);

        // Update threat level
        if (newScore > 75) {
            THREAT_LEVEL.innerText = 'DANGER';
            THREAT_LEVEL_CONTAINER.className = 'threat-level danger-state';
            THREAT_SCORE.className = 'value text-danger';
        } else if (newScore > 35) {
            THREAT_LEVEL.innerText = 'WARNING';
            THREAT_LEVEL_CONTAINER.className = 'threat-level warning-state';
            THREAT_SCORE.className = 'value text-warning';
        } else {
            THREAT_LEVEL.innerText = 'NORMAL';
            THREAT_LEVEL_CONTAINER.className = 'threat-level';
            THREAT_SCORE.className = 'value text-primary';
        }
    }, 3000);

    // Occasional new logs
    setInterval(() => {
        if (Math.random() > 0.6) {
            const events = [
                { type: 'NORMAL', msg: 'SCAN COMPLETE', colorClass: 'log-normal' },
                { type: 'MOTION', msg: 'MINOR MOVEMENT DETECTED', colorClass: 'log-motion' },
                { type: 'SYSTEM', msg: 'NETWORK PING: 24ms', colorClass: 'log-system' },
                { type: 'OBJECT', msg: 'OBJECT TRACKING UPDATED', colorClass: 'log-motion' }
            ];
            const event = events[Math.floor(Math.random() * events.length)];
            addLogEntry(event.type, event.msg, event.colorClass);
        }
    }, 4500);

    // Very rare critical log
    setInterval(() => {
        if (Math.random() > 0.8) {
            addLogEntry('DANGER', 'UNAUTHORIZED ACCESS ATTEMPT', 'log-danger');
            // Spike threat score
            THREAT_SCORE.innerText = (parseFloat(THREAT_SCORE.innerText) + 15).toFixed(1);
        }
    }, 20000);
}

// Bounding box jitter to simulate live tracking
function animateBoundingBoxes() {
    const boxes = document.querySelectorAll('.bounding-box');
    setInterval(() => {
        boxes.forEach(box => {
            const currentTop = parseFloat(box.style.top);
            const currentLeft = parseFloat(box.style.left);
            
            // Jitter by a tiny percentage
            const topJitter = (Math.random() * 0.4 - 0.2);
            const leftJitter = (Math.random() * 0.4 - 0.2);
            
            box.style.top = `${currentTop + topJitter}%`;
            box.style.left = `${currentLeft + leftJitter}%`;
        });
    }, 200);
}

// Start everything
setInterval(updateClock, 1000);
updateClock();
initLogs();
simulateActivity();
animateBoundingBoxes();
