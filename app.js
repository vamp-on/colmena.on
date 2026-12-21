"use strict";
document.documentElement.classList.add("js");

const CLAVE = "curso-ai-hechos";
const modulos = [...document.querySelectorAll(".modulo")];
const total = modulos.length;
let hechos = new Set();
try { hechos = new Set(JSON.parse(localStorage.getItem(CLAVE)) || []); } catch { /* sin almacenamiento */ }

function guardar() {
  try { localStorage.setItem(CLAVE, JSON.stringify([...hechos])); } catch { /* modo privado */ }
}

function pintar() {
  const n = hechos.size;
  const siguiente = modulos.findIndex((_, i) => !hechos.has(i));
  document.querySelectorAll("a[data-n]").forEach(a => {
    const hecho = hechos.has(Number(a.dataset.n));
    a.classList.toggle("hecho", hecho);
    if (hecho) a.setAttribute("title", "Terminado"); else a.removeAttribute("title");
  });
  document.querySelectorAll(".avance").forEach(p => {
    p.textContent = `${n} de ${total} celdas con miel`;
  });
  const seguir = document.getElementById("seguir");
  seguir.href = siguiente < 0 ? "#m12" : `#m${siguiente}`;
  seguir.textContent = siguiente < 0 ? "Repasar el proyecto final"
    : `${n ? "Seguir con" : "Empezar"} el módulo ${siguiente}`;
  modulos.forEach((m, i) => {
    const b = m.querySelector(".hecho-btn");
    const si = hechos.has(i);
    b.setAttribute("aria-pressed", si);
    b.textContent = si ? "Celda llena (quitar)" : "Terminé: llenar la celda";
  });
}

modulos.forEach((m, i) => {
  const enlaces = [
    i > 0 ? `<a href="#m${i - 1}">Módulo anterior</a>` : `<a href="#inicio">Inicio</a>`,
    i < total - 1 ? `<a href="#m${i + 1}">Módulo siguiente</a>` : `<a href="#inicio">Ver mi panal</a>`,
  ];
  const fin = m.querySelector(".fin");
  fin.innerHTML = `<button type="button" class="hecho-btn"></button><nav aria-label="Cambiar de módulo">${enlaces.join("")}</nav>`;
  fin.querySelector("button").addEventListener("click", () => {
    hechos.has(i) ? hechos.delete(i) : hechos.add(i);
    guardar();
    pintar();
  });
});

function mostrar(mover) {
  const id = location.hash.slice(1);
  if (id === "contenido") return;
  const pedida = document.getElementById(id);
  const vista = pedida?.matches(".vista,.modulo") ? pedida : document.getElementById("inicio");
  document.querySelectorAll(".vista,.modulo").forEach(s => s.classList.toggle("activo", s === vista));
  document.querySelectorAll("#temario a,.tira a").forEach(a => {
    a.getAttribute("href") === `#${vista.id}` ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current");
  });
  const titulo = vista.querySelector("h1,h2");
  const base = "colmena.on: AI Engineer desde cero";
  document.title = vista.id === "inicio" ? base : `${titulo.textContent} | colmena.on`;
  if (mover) { window.scrollTo(0, 0); titulo.focus({ preventScroll: true }); }
}
addEventListener("hashchange", () => mostrar(true));

document.addEventListener("click", async e => {
  const temario = document.getElementById("temario");
  if (e.target.closest("#temario a") && temario.matches(":popover-open")) temario.hidePopover();
  const b = e.target.closest(".copiar");
  if (!b) return;
  const codigo = b.closest("figure").querySelector("code");
  try {
    await navigator.clipboard.writeText(codigo.textContent);
    b.textContent = "Copiado";
  } catch {
    getSelection().selectAllChildren(codigo);
    b.textContent = "Selecciona y copia";
  }
  setTimeout(() => { b.textContent = "Copiar"; }, 1600);
});

pintar();
mostrar(false);
