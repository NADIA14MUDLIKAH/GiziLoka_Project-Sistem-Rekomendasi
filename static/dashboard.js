document.addEventListener("DOMContentLoaded", function () {

    const rawData = document.getElementById('chartData');
    if (!rawData || !rawData.textContent.trim()) return;

    const akgData = JSON.parse(rawData.textContent);
    const ctx = document.getElementById('akgChart').getContext('2d');

    // Gradient warna (lebih modern)
    const greenGradient = ctx.createLinearGradient(0, 0, 0, 250);
    greenGradient.addColorStop(0, 'rgba(56,161,105,0.95)');
    greenGradient.addColorStop(1, 'rgba(56,161,105,0.25)');

    const orangeGradient = ctx.createLinearGradient(0, 0, 0, 250);
    orangeGradient.addColorStop(0, 'rgba(221,107,32,0.95)');
    orangeGradient.addColorStop(1, 'rgba(221,107,32,0.25)');

    new Chart(ctx, {
        type: 'bar',
        data: {
            // Hanya memasukkan 4 komponen makronutrien (dalam Gram)
            labels: [
                'Protein (g)',
                'Lemak (g)',
                'Karbohidrat (g)',
                'Serat (g)'
            ],
            datasets: [{
                label: 'Kebutuhan Makronutrien Harian',
                data: [
                    akgData.protein_g,
                    akgData.lemak_total_g,
                    akgData.karbohidrat_g,
                    akgData.serat_g
                ],
                // Warna selang-seling menggunakan gradient bawaanmu
                backgroundColor: [
                    greenGradient,
                    orangeGradient,
                    greenGradient,
                    orangeGradient
                ],
                borderRadius: 12,
                borderSkipped: false,
                hoverBorderWidth: 2,
                borderColor: [
                    'rgba(56,161,105,1)',
                    'rgba(221,107,32,1)',
                    'rgba(56,161,105,1)',
                    'rgba(221,107,32,1)'
                ],
                borderWidth: 1
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            animation: {
                duration: 1200,
                easing: 'easeOutQuart'
            },

            plugins: {
                legend: {
                    display: false
                },

                tooltip: {
                    backgroundColor: '#ffffff',
                    titleColor: '#2d3748',
                    bodyColor: '#2d3748',
                    borderColor: '#e2e8f0',
                    borderWidth: 1,
                    cornerRadius: 10,
                    padding: 10,
                    displayColors: false,

                    callbacks: {
                        label: function(context) {
                            // Menambahkan teks 'g' di dalam kotak hitam saat grafik disentuh
                            return context.raw + ' g';
                        }
                    }
                }
            },

            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        color: '#2d3748', // Warna dipergelap agar lebih kontras dan tegas
                        font: {
                            size: 13,      // Ukuran teks diperbesar
                            weight: '800', // Ketebalan font dimaksimalkan (Extra Bold)
                            family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                        }
                    }
                },

                y: {
                    beginAtZero: true,

                    grid: {
                        color: 'rgba(0,0,0,0.05)'
                    },

                    ticks: {
                        color: '#718096'
                    }
                }
            }
        }
    });
});document.addEventListener("DOMContentLoaded", function () {

    const rawData = document.getElementById('chartData');
    if (!rawData || !rawData.textContent.trim()) return;

    const akgData = JSON.parse(rawData.textContent);
    const ctx = document.getElementById('akgChart').getContext('2d');

    // Gradient warna (lebih modern)
    const greenGradient = ctx.createLinearGradient(0, 0, 0, 250);
    greenGradient.addColorStop(0, 'rgba(56,161,105,0.95)');
    greenGradient.addColorStop(1, 'rgba(56,161,105,0.25)');

    const orangeGradient = ctx.createLinearGradient(0, 0, 0, 250);
    orangeGradient.addColorStop(0, 'rgba(221,107,32,0.95)');
    orangeGradient.addColorStop(1, 'rgba(221,107,32,0.25)');

    new Chart(ctx, {
        type: 'bar',
        data: {
            // Hanya memasukkan 4 komponen makronutrien (dalam Gram)
            labels: [
                'Protein (g)',
                'Lemak (g)',
                'Karbohidrat (g)',
                'Serat (g)'
            ],
            datasets: [{
                label: 'Kebutuhan Makronutrien Harian',
                data: [
                    akgData.protein_g,
                    akgData.lemak_total_g,
                    akgData.karbohidrat_g,
                    akgData.serat_g
                ],
                // Warna selang-seling menggunakan gradient bawaanmu
                backgroundColor: [
                    greenGradient,
                    orangeGradient,
                    greenGradient,
                    orangeGradient
                ],
                borderRadius: 12,
                borderSkipped: false,
                hoverBorderWidth: 2,
                borderColor: [
                    'rgba(56,161,105,1)',
                    'rgba(221,107,32,1)',
                    'rgba(56,161,105,1)',
                    'rgba(221,107,32,1)'
                ],
                borderWidth: 1
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            animation: {
                duration: 1200,
                easing: 'easeOutQuart'
            },

            plugins: {
                legend: {
                    display: false
                },

                tooltip: {
                    backgroundColor: '#ffffff',
                    titleColor: '#2d3748',
                    bodyColor: '#2d3748',
                    borderColor: '#e2e8f0',
                    borderWidth: 1,
                    cornerRadius: 10,
                    padding: 10,
                    displayColors: false,

                    callbacks: {
                        label: function(context) {
                            // Menambahkan teks 'g' di dalam kotak hitam saat grafik disentuh
                            return context.raw + ' g';
                        }
                    }
                }
            },

            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        color: '#2d3748', // Warna dipergelap agar lebih kontras dan tegas
                        font: {
                            size: 13,      // Ukuran teks diperbesar
                            weight: '800', // Ketebalan font dimaksimalkan (Extra Bold)
                            family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
                        }
                    }
                },

                y: {
                    beginAtZero: true,

                    grid: {
                        color: 'rgba(0,0,0,0.05)'
                    },

                    ticks: {
                        color: '#718096'
                    }
                }
            }
        }
    });
});