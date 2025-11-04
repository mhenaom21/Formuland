// static/js/validations.js
document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('form[data-validated="true"]');
  if (!form) return;

  const nombre = form.querySelector('input[name="nombre"]');
  const edad = form.querySelector('input[name="edad"]');
  const correo = form.querySelector('input[name="correo"]');

  function setError(el, msg) {
    let node = el.parentElement.querySelector('.text-error');
    if (!node) {
      node = document.createElement('div');
      node.className = 'text-error';
      el.parentElement.appendChild(node);
    }
    node.textContent = msg;
  }
  function clearError(el) {
    const node = el.parentElement.querySelector('.text-error');
    if (node) node.textContent = '';
  }

  function validateNombre() {
    const val = nombre.value.trim();
    if (!val) { setError(nombre, 'Este campo es obligatorio.'); return false; }
    if (/\d/.test(val)) { setError(nombre, 'El nombre no puede contener números.'); return false; }
    clearError(nombre); return true;
  }
  function validateEdad() {
    const val = edad.value.trim();
    if (!val) { setError(edad, 'Este campo es obligatorio.'); return false; }
    const n = Number(val);
    if (Number.isNaN(n) || !Number.isInteger(n)) { setError(edad, 'Ingrese un número entero.'); return false; }
    if (n < 5) { setError(edad, 'La edad debe ser >= 5.'); return false; }
    clearError(edad); return true;
  }
  function validateCorreo() {
    const val = correo.value.trim();
    if (!val) { setError(correo, 'Este campo es obligatorio.'); return false; }
    // simple email regex (suficiente para UI)
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!re.test(val)) { setError(correo, 'Formato de correo inválido.'); return false; }
    clearError(correo); return true;
  }

  nombre.addEventListener('input', validateNombre);
  edad.addEventListener('input', validateEdad);
  correo.addEventListener('input', validateCorreo);

  form.addEventListener('submit', (e) => {
    const ok = validateNombre() & validateEdad() & validateCorreo();
    if (!ok) {
      e.preventDefault();
      const firstError = form.querySelector('.text-error:not(:empty)');
      if (firstError) firstError.scrollIntoView({behavior:'smooth', block:'center'});
    }
  });
});
