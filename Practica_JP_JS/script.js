var indice = 0;
var indice2 = 0;

window.onload=function(){
    //this.alert("Ingresando a la Aplicación")
}

function otraFuncion(){
    console.log("Mensaje de Pruega");
}

function mostrarVariables(){
    let variable = 12345;
    let variableString = "Hola a todos";
    let variableArray = ['elemento1', 'elemento2'];
    console.log(variable);
    console.log(variableString);
    console.log(variableArray);
    console.log(variableArray[0]);
}

function concatenarVariables(parametro1, parametro2){
    let texto = "Hola" + parametro1 + parametro2; //Concatena
    let resultado = parametro1 + parametro2; //Ejecuta una suma
    console.log(texto);
}

function mostrarObjetos (){
    let objetoTipoJson={"elemento1":"valor1", "elemento2":"valor2", "elemento3":"valor3"}
    console.log(objetoTipoJson);
    console.log(objetoTipoJson.elemento1)
}

function mostrarObjetosClasicos(){
    let objeto = new Object();
    objeto.nombre = 'Alumno Titular';
    objeto.correo = 'correo@gmail.com';
    objeto.telefono = 23569874
    console.log(objeto.correo);
    console.log(objeto);
    funcionesAnidadas(objeto);
    eliminarPropiedadDeObjetos(objeto);
}

function funcionesAnidadas(argument){
    console.log(argument.nombre);
}

function eliminarPropiedadDeObjetos(objeto){
    if(delete objeto.correo){
       console.log("validacion => " + objeto.correo); 
    }
}

function manipularElementosDelDom(){
    let elemento = document.getElementById("prueba4");
    let elemento2 = document.getElementsByName("cajaDeTexto")[0].value;

    console.log(elemento.value);
    console.log(elemento2);
}

function borrandoValores(idElemento){
    idElemento.value="";
    console.log(idElemento.value);
}

function elementosEnEjecucion(){
    let e = document.createElement('div');
    let e2 = document.createElement('input')
    let container = document.getElementById("container");
    e.append("Texto de Prueba");
    e2.setAttribute("type", "text");
    e2.setAttribute("id", indice);
    e2.setAttribute("value", "Elemento Creado en Ejecucion");
    container.append(e);
    container.append(e2);
    indice = indice + 1;
}

function eliminarElementosEnEjecucion(){
    let elemento = document.getElementById(indice2);
    elemento.remove();
    indice2 = indice2 + 1;
}

function desestructurarArray(){
    let miArray = ['uno', 'dos', 'tres'];
    let [a,b,c] = miArray;
    console.log(a);
    console.log(b);
    console.log(c);
    console.log(a + " - " + b);
}

function manejoDeExcepciones(){
    try {
       elementoNoExiste();
    } catch (error) {
        console.log(error);
        console.error(error);
    }
}




