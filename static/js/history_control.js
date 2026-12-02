document.addEventListener('DOMContentLoaded', function() {
    // Prevenir el uso del botón de retroceso para volver a la página de login
    window.onpageshow = function(event) {
        if (event.persisted) {
            window.location.reload();
        }
    };

    // Reemplazar la entrada actual en el historial
    window.history.replaceState(null, document.title, window.location.href);

    // Manejar el evento popstate (cuando se presiona el botón de retroceso)
    window.addEventListener('popstate', function(event) {
        // Redireccionar a la página principal de la aplicación
        window.location.href = "/proyecto_matriz_de_soluciones/"; // Ajusta esta URL a tu ruta real
    });
});
