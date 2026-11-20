/**
 * Vista de Socio: arma el JSON que ve el cliente. Convierte `bloqueado`
 * de 0 / 1 (como lo guarda SQLite) a true / false.
 */

function socioView(socio) {
  return {
    id: socio.id,
    nombre: socio.nombre,
    dni: socio.dni,
    email: socio.email,
    bloqueado: socio.bloqueado === 1,
  };
}

function sociosView(socios) {
  return socios.map(socioView);
}

module.exports = { socioView, sociosView };
