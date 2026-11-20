/**
 * Funciones de validación de datos de entrada, compartidas por los services.
 *
 * Las de campos (textoObligatorio, enteroNoNegativo...) no lanzan el error
 * en el momento: agregan el problema a la lista `errores`. Así, si faltan
 * varios campos, la respuesta los informa todos juntos y no de a uno.
 */

const AppError = require("../errors/app-error");

/** Convierte el :id de la URL a número entero positivo, o responde 400. */
function validarId(valor, nombre = "id") {
  const id = Number(valor);
  if (!Number.isInteger(id) || id <= 0) {
    throw AppError.datosInvalidos(`El ${nombre} debe ser un número entero positivo.`);
  }
  return id;
}

function textoObligatorio(datos, campo, errores) {
  const valor = datos[campo];
  if (typeof valor !== "string" || valor.trim() === "") {
    errores.push(`El campo '${campo}' es obligatorio y debe ser un texto.`);
    return undefined;
  }
  return valor.trim();
}

function enteroNoNegativo(datos, campo, errores) {
  const valor = datos[campo];
  if (!Number.isInteger(valor) || valor < 0) {
    errores.push(`El campo '${campo}' es obligatorio y debe ser un número entero mayor o igual a 0.`);
    return undefined;
  }
  return valor;
}

function booleanoOpcional(datos, campo, errores, valorPorDefecto) {
  const valor = datos[campo];
  if (valor === undefined) {
    return valorPorDefecto;
  }
  if (typeof valor !== "boolean") {
    errores.push(`El campo '${campo}' debe ser true o false.`);
    return undefined;
  }
  return valor;
}

/** Si se acumuló algún error, responde 400 con todos juntos. */
function lanzarSiHayErrores(errores) {
  if (errores.length > 0) {
    throw AppError.datosInvalidos("Los datos enviados no son válidos.", errores);
  }
}

module.exports = { validarId, textoObligatorio, enteroNoNegativo, booleanoOpcional, lanzarSiHayErrores };
