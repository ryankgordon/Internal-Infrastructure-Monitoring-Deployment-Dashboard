const API_URL = "http://127.0.0.1:5000/dashboard";
const MAX_POINTS = 20;

/* =========================
   Chart Setup
========================= */

const cpuCtx = document.getElementById("cpuChart").getContext("2d");
const memoryCtx = document.getElementById("memoryChart").getContext("2d");
const diskCtx = document.getElementById("diskChart").getContext("2d");

const cpuChart = new Chart(cpuCtx, {
    type: "line",
    data: {
        labels: [],
        datasets: [{
            label: "CPU Load (%)",
            data: [],
            borderColor: "rgba(75, 192, 192, 1)",
            backgroundColor: "rgba(75, 192, 192, 0.2)",
            borderWidth: 2,
            tension: 0.3
        }]
    },
    options: {
        responsive: true,
        scales: {
            x: { title: { display: true, text: "Time" } },
            y: { beginAtZero: true, max: 100 }
        }
    }
});

const memoryChart = new Chart(memoryCtx, {
    type: "line",
    data: {
        labels: [],
        datasets: [{
            label: "Memory Usage (%)",
            data: [],
            borderColor: "rgba(255, 99, 132, 1)",
            backgroundColor: "rgba(255, 99, 132, 0.2)",
            borderWidth: 2,
            tension: 0.3
        }]
    },
    options: {
        responsive: true,
        scales: {
            x: { title: { display: true, text: "Time" } },
            y: { beginAtZero: true, max: 100 }
        }
    }
});

const diskChart = new Chart(diskCtx, {
    type: "line",
    data: {
        labels: [],
        datasets: [{
            label: "Disk Usage (%)",
            data: [],
            borderColor: "rgba(54, 162, 235, 1)",
            backgroundColor: "rgba(54, 162, 235, 0.2)",
            borderWidth: 2,
            tension: 0.3
        }]
    },
    options: {
        responsive: true,
        scales: {
            x: { title: { display: true, text: "Time" } },
            y: { beginAtZero: true, max: 100 }
        }
    }
});

/* =========================
   Fetch & Update Metrics
========================= */

async function fetchMetrics() {
    try {
        const response = await fetch(API_URL);
        const data = await response.json();

        if (!data || data.length === 0) return;

        // Use the latest row
        const latest = data[data.length - 1];

        // Convert timestamp to local time string
        const timeLabel = new Date(latest.timestamp).toLocaleTimeString("en-US", {
        timeZone: "America/New_York", 
        hour: '4-digit', 
        minute: '4-digit', 
        second: '4-digit'
            });

        // Convert memory used to percentage
        const memoryPercent = (latest.memory_used / latest.memory_total) * 100;

        // Disk percent might be stored as string like "40%", so remove %
        const diskPercent = parseFloat(latest.disk_percent.replace('%',''));

        // Update charts
        updateChart(cpuChart, timeLabel, latest.cpu_load);
        updateChart(memoryChart, timeLabel, memoryPercent);
        updateChart(diskChart, timeLabel, diskPercent);

    } catch (error) {
        console.error("Error fetching metrics:", error);
    }
}

/* =========================
   Helper Function
========================= */

function updateChart(chart, label, value) {
    if (chart.data.labels.length >= MAX_POINTS) {
        chart.data.labels.shift();
        chart.data.datasets[0].data.shift();
    }

    chart.data.labels.push(label);
    chart.data.datasets[0].data.push(Number(value.toFixed(2)));
    chart.update();
}

/* =========================
   Poll every 5 seconds
========================= */

setInterval(fetchMetrics, 1000);
fetchMetrics();
