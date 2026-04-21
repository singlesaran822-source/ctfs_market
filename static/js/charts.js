// CTF's Market — Chart.js Initialisation
// `company` is injected by dashboard.html as a global variable

const PIE_COLORS = [
  '#00d4aa', '#ffd700', '#6c63ff', '#ff6b6b', '#4ecdc4',
  '#45b7d1', '#f7b731', '#fd9644', '#a55eea', '#26de81'
];

const CHART_DEFAULTS = {
  responsive: true,
  maintainAspectRatio: false,
  animation: { duration: 900, easing: 'easeOutQuart' },
  plugins: {
    legend: { display: false },
    tooltip: {
      backgroundColor: 'rgba(15,22,41,0.95)',
      borderColor: 'rgba(0,212,170,0.3)',
      borderWidth: 1,
      titleColor: '#f0f4ff',
      bodyColor: '#8899bb',
      padding: 12,
      cornerRadius: 10,
    }
  }
};

// ── Helper: create Chart.js gradient ─────────────────────────
function makeGradient(ctx, color, alpha1, alpha2) {
  const grad = ctx.createLinearGradient(0, 0, 0, ctx.canvas.height);
  grad.addColorStop(0, color.replace(')', `, ${alpha1})`).replace('rgb', 'rgba'));
  grad.addColorStop(1, color.replace(')', `, ${alpha2})`).replace('rgb', 'rgba'));
  return grad;
}

// ══ BAR CHART — Monthly High vs Low ══════════════════════════
function initBarChart() {
  const ctx = document.getElementById('barChart').getContext('2d');
  const months = company.monthly_data.map(d => d.month);
  const highs  = company.monthly_data.map(d => d.high);
  const lows   = company.monthly_data.map(d => d.low);

  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: months,
      datasets: [
        {
          label: 'Monthly High',
          data: highs,
          backgroundColor: 'rgba(0,212,170,0.75)',
          borderColor: '#00d4aa',
          borderWidth: 1,
          borderRadius: 6,
          borderSkipped: false,
        },
        {
          label: 'Monthly Low',
          data: lows,
          backgroundColor: 'rgba(255,82,82,0.6)',
          borderColor: '#ff5252',
          borderWidth: 1,
          borderRadius: 6,
          borderSkipped: false,
        }
      ]
    },
    options: {
      ...CHART_DEFAULTS,
      plugins: {
        ...CHART_DEFAULTS.plugins,
        legend: {
          display: true,
          labels: {
            color: '#8899bb',
            font: { family: 'Inter', size: 12 },
            usePointStyle: true,
            pointStyle: 'rect',
            padding: 16,
          }
        }
      },
      scales: {
        x: {
          grid: { color: 'rgba(255,255,255,0.04)', drawBorder: false },
          ticks: { color: '#8899bb', font: { family: 'Inter', size: 11 } },
          border: { display: false }
        },
        y: {
          grid: { color: 'rgba(255,255,255,0.04)', drawBorder: false },
          ticks: {
            color: '#8899bb',
            font: { family: 'Inter', size: 11 },
            callback: v => '$' + v.toFixed(0)
          },
          border: { display: false }
        }
      }
    }
  });
}

// ══ PIE CHART — Revenue Segments ═════════════════════════════
function initPieChart() {
  const ctx = document.getElementById('pieChart').getContext('2d');
  const labels = company.products.map(p => p.name);
  const data   = company.products.map(p => p.pct);
  const colors = PIE_COLORS.slice(0, labels.length);

  new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels,
      datasets: [{
        data,
        backgroundColor: colors,
        borderColor: '#0f1629',
        borderWidth: 3,
        hoverOffset: 12,
      }]
    },
    options: {
      ...CHART_DEFAULTS,
      cutout: '62%',
      plugins: {
        ...CHART_DEFAULTS.plugins,
        tooltip: {
          ...CHART_DEFAULTS.plugins.tooltip,
          callbacks: {
            label: ctx => ` ${ctx.label}: ${ctx.parsed}%`
          }
        }
      }
    }
  });

  // Build custom legend
  const legend = document.getElementById('pie-legend');
  labels.forEach((label, i) => {
    const item = document.createElement('div');
    item.style.cssText = `display:flex;align-items:center;gap:6px;font-size:0.75rem;color:#8899bb`;
    item.innerHTML = `<span style="width:10px;height:10px;border-radius:50%;background:${colors[i]};display:inline-block;flex-shrink:0"></span>${label} (${data[i]}%)`;
    legend.appendChild(item);
  });
}

// ══ LINE CHART — Price History + Predictions ══════════════════
function initLineChart() {
  const ctx = document.getElementById('lineChart').getContext('2d');
  const histLen = company.price_history.length;
  const predLen = company.predictions.length;

  const histLabels = company.price_history.map((_, i) => `W${i + 1}`);
  const predLabels = company.predictions.map((_, i) => `W${histLen + i + 1}`);
  const allLabels  = [...histLabels, ...predLabels];

  const histData = [...company.price_history, ...Array(predLen).fill(null)];
  const predData = [...Array(histLen - 1).fill(null), company.price_history[histLen - 1], ...company.predictions];

  const gradTeal = ctx.createLinearGradient(0, 0, 0, 320);
  gradTeal.addColorStop(0, 'rgba(0,212,170,0.25)');
  gradTeal.addColorStop(1, 'rgba(0,212,170,0)');

  const gradGold = ctx.createLinearGradient(0, 0, 0, 320);
  gradGold.addColorStop(0, 'rgba(255,215,0,0.2)');
  gradGold.addColorStop(1, 'rgba(255,215,0,0)');

  new Chart(ctx, {
    type: 'line',
    data: {
      labels: allLabels,
      datasets: [
        {
          label: 'Historical Price',
          data: histData,
          borderColor: '#00d4aa',
          borderWidth: 2.5,
          pointRadius: 0,
          pointHoverRadius: 5,
          pointHoverBackgroundColor: '#00d4aa',
          fill: true,
          backgroundColor: gradTeal,
          tension: 0.4,
          spanGaps: false,
        },
        {
          label: 'Predicted Price',
          data: predData,
          borderColor: '#ffd700',
          borderWidth: 2.5,
          borderDash: [6, 4],
          pointRadius: 4,
          pointBackgroundColor: '#ffd700',
          pointBorderColor: '#0f1629',
          pointBorderWidth: 2,
          fill: true,
          backgroundColor: gradGold,
          tension: 0.4,
          spanGaps: false,
        }
      ]
    },
    options: {
      ...CHART_DEFAULTS,
      interaction: { mode: 'index', intersect: false },
      plugins: {
        ...CHART_DEFAULTS.plugins,
        legend: {
          display: true,
          labels: {
            color: '#8899bb',
            font: { family: 'Inter', size: 12 },
            usePointStyle: true,
            padding: 16,
          }
        },
        tooltip: {
          ...CHART_DEFAULTS.plugins.tooltip,
          callbacks: {
            label: ctx => ` ${ctx.dataset.label}: $${ctx.parsed.y != null ? ctx.parsed.y.toFixed(2) : 'N/A'}`
          }
        }
      },
      scales: {
        x: {
          grid: { color: 'rgba(255,255,255,0.03)', drawBorder: false },
          ticks: {
            color: '#8899bb',
            font: { family: 'Inter', size: 10 },
            maxTicksLimit: 12,
            maxRotation: 0,
          },
          border: { display: false }
        },
        y: {
          grid: { color: 'rgba(255,255,255,0.04)', drawBorder: false },
          ticks: {
            color: '#8899bb',
            font: { family: 'Inter', size: 11 },
            callback: v => '$' + v.toFixed(0)
          },
          border: { display: false }
        }
      }
    }
  });
}

// ── Init all charts on page load ──────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  initBarChart();
  initPieChart();
  initLineChart();
});
