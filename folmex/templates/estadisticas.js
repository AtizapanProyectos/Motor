// Función para redirigir
function redirigir(element) {
    var url = element.getAttribute('data-url');
    window.location.href = url;
}

// Cambiar entre modo claro y oscuro
function toggleTheme() {
    document.body.setAttribute('data-theme',
        document.body.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
    const themeIcon = document.querySelector('.theme-toggle i');
    themeIcon.className = document.body.getAttribute('data-theme') === 'dark'
        ? 'fas fa-sun'
        : 'fas fa-moon';
}

// Inicializar tema al cargar la página
document.addEventListener('DOMContentLoaded', function() {
    document.body.setAttribute('data-theme', 'light');

    // Cambiar período de estadísticas
    document.querySelectorAll('.period-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const periodo = this.getAttribute('data-periodo');

            // Actualizar UI
            document.querySelectorAll('.period-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');

            // Enviar solicitud al servidor
            fetch(actualizar_periodo_url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': document.querySelector('meta[name="csrf-token"]').getAttribute('content')
                },
                body: JSON.stringify({ periodo: periodo })
            })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    // Recargar la página para mostrar las nuevas estadísticas
                    window.location.reload();
                }
            });
        });
    });

    // Función para obtener colores aleatorios pero consistentes
    function getColorScheme(count) {
        const baseColors = [
            'rgba(54, 162, 235, 0.7)',  // Azul
            'rgba(255, 99, 132, 0.7)',  // Rojo
            'rgba(75, 192, 192, 0.7)',  // Verde
            'rgba(255, 159, 64, 0.7)',  // Naranja
            'rgba(153, 102, 255, 0.7)', // Púrpura
            'rgba(255, 205, 86, 0.7)',  // Amarillo
            'rgba(201, 203, 207, 0.7)', // Gris
        ];

        let colors = [];
        for (let i = 0; i < count; i++) {
            colors.push(baseColors[i % baseColors.length]);
        }
        return colors;
    }

    // Opciones comunes para ambos gráficos
    const chartOptions = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                position: 'bottom',
                labels: {
                    color: getComputedStyle(document.body).getPropertyValue('--primary-text')
                }
            }
        },
        scales: {
            x: {
                ticks: {
                    color: getComputedStyle(document.body).getPropertyValue('--primary-text')
                },
                grid: {
                    color: getComputedStyle(document.body).getPropertyValue('--border-color')
                }
            },
            y: {
                beginAtZero: true,
                ticks: {
                    color: getComputedStyle(document.body).getPropertyValue('--primary-text')
                },
                grid: {
                    color: getComputedStyle(document.body).getPropertyValue('--border-color')
                }
            }
        }
    };

    // Definir datos para los gráficos (estos datos deben venir del backend)
    const defectosData = {
        labels: defectos_labels || [],
        datasets: [{
            label: 'Cantidad de defectos',
            data: defectos_valores || [],
            backgroundColor: getColorScheme(defectos_labels ? defectos_labels.length : 0),
            borderWidth: 1
        }]
    };

    const efectividadData = {
        labels: ['Efectivo', 'No efectivo', 'Neutral'],
        datasets: [{
            data: efectividad_valores || [0, 0, 0],
            backgroundColor: [
                'rgba(75, 192, 192, 0.7)',  // Verde para efectivo
                'rgba(255, 99, 132, 0.7)',  // Rojo para no efectivo
                'rgba(255, 205, 86, 0.7)'   // Amarillo para neutral
            ],
            borderWidth: 1
        }]
    };

    // Inicializar gráfico de defectos
    const ctxDefectos = document.getElementById('defectosChart').getContext('2d');
    new Chart(ctxDefectos, {
        type: 'bar',
        data: defectosData,
        options: chartOptions
    });

    // Inicializar gráfico de efectividad
    const ctxEfectividad = document.getElementById('efectividadChart').getContext('2d');
    new Chart(ctxEfectividad, {
        type: 'doughnut',
        data: efectividadData,
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        color: getComputedStyle(document.body).getPropertyValue('--primary-text')
                    }
                }
            }
        }
    });
});
