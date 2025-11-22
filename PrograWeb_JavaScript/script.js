document.getElementById("calcular").addEventListener("click", function() {
    const nombre = document.getElementById("nombre").value.trim();
    const precio = parseFloat(document.getElementById("precio").value);
    const cantidad = parseInt(document.getElementById("cantidad").value);
    const resultado = document.getElementById("resultado");

    if (!precio || !cantidad || precio <= 0 || cantidad <= 0) {
        resultado.textContent = "Por favor, ingresa precio y cantidad válidos";
        return;
    }

    const total = precio * cantidad;
    resultado.textContent = `Cliente: ${nombre || "Usuario Anónimo"} - total a pagar: Q${total}`;
});