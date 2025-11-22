function calcularDescuento() {
let precio = parseFloat(document.getElementById("precio").value);
let descuento = parseFloat(document.getElementById("descuento").value);
let descripcion = document.getElementById("descripcion").value;


if (isNaN(precio) || isNaN(descuento)) {
document.getElementById("resultado").innerText = "Por favor ingresa valores válidos.";
return;
}


let precioFinal = precio - (precio * descuento / 100);
precioFinal = precioFinal.toFixed(2);


document.getElementById("resultado").innerHTML =
`Producto: <strong>${descripcion}</strong><br>Precio con descuento: <strong>Q${precioFinal}</strong>`;
}