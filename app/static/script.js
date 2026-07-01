// =====================================================
// UI helpers
// =====================================================

// Ajustar tamaño del textarea automáticamente
function autoResize(el) {
  el.style.height = "auto";
  el.style.height = el.scrollHeight + "px";
}

// Mostrar mensajes de estado
function setStatus(message = "", type = "info") {
  const status = document.getElementById("status");
  status.textContent = message;
  status.className = `status ${type}`;
}

// =====================================================
// Crear secreto (SOLO TEXTO)
// =====================================================
async function createSecret() {
  const textInput = document.getElementById("secretInput");
  const ttlInput = document.getElementById("ttlInput");
  const viewsInput = document.getElementById("viewsInput");
  const multiRead = document.getElementById("multiReadInput");

  const secret = textInput.value.trim();

  if (!secret) {
    setStatus(" Debes escribir un secreto.", "error");
    return;
  }

  setStatus(" Creando enlace...", "info");

  const payload = {
    secret: secret,
    ttl_seconds: Number(ttlInput.value) * 3600,
    allow_multiple_reads: multiRead.checked,
    max_views: multiRead.checked ? Number(viewsInput.value) : 1
  };

  try {
    const res = await fetch("/api/secrets", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(payload)
    });

    if (!res.ok) {
      throw new Error("Error creando el secreto");
    }

    const data = await res.json();
    const fullUrl = `${location.origin}${data.url}`;

    document.getElementById("secretUrl").value = fullUrl;
    document.getElementById("linkBox").classList.remove("hidden");

    setStatus(" Enlace creado correctamente.", "success");

  } catch (err) {
    setStatus(" Error al crear el secreto.", "error");
  }
}

// =====================================================
// Copiar enlace
// =====================================================
function copyURL() {
  const input = document.getElementById("secretUrl");

  if (!input.value) {
    setStatus(" No hay enlace para copiar.", "warning");
    return;
  }

  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(input.value)
      .then(() => setStatus(" Enlace copiado.", "success"))
      .catch(() => fallbackCopy(input));
  } else {
    fallbackCopy(input);
  }
}

function fallbackCopy(input) {
  input.removeAttribute("readonly");
  input.select();
  input.setSelectionRange(0, 99999);

  try {
    document.execCommand("copy");
    setStatus(" Enlace copiado.", "success");
  } catch {
    setStatus(" No se pudo copiar.", "error");
  }

  input.setAttribute("readonly", true);
  window.getSelection().removeAllRanges();
}

// =====================================================
// Revelar secreto desde input
// =====================================================
function revealFromInput() {
  const input = document.getElementById("revealInput").value.trim();

  if (!input) {
    setStatus(" Ingresa un enlace o código.", "error");
    return;
  }

  const sid = extractSid(input);
  if (!sid) {
    setStatus(" Enlace inválido.", "error");
    return;
  }

  window.location.href = `/s/${sid}`;
}

function extractSid(text) {
  const match = text.match(/\/s\/([^\/]+)/);
  return match ? match[1] : text;
}

// =====================================================
// Tema claro / oscuro
// =====================================================
function toggleTheme() {
  const body = document.body;
  const next = body.dataset.theme === "dark" ? "light" : "dark";
  body.dataset.theme = next;
  localStorage.setItem("theme", next);
}

function loadTheme() {
  const saved = localStorage.getItem("theme");
  if (saved) document.body.dataset.theme = saved;
}

// =====================================================
// Limpiar vista
// =====================================================
function resetView() {
  document.getElementById("secretInput").value = "";
  document.getElementById("revealInput").value = "";
  document.getElementById("secretUrl").value = "";

  document.getElementById("linkBox").classList.add("hidden");
  setStatus("");
}

// =====================================================
// INIT
// =====================================================
document.addEventListener("DOMContentLoaded", () => {
  loadTheme();

  document.getElementById("createBtn")
    .addEventListener("click", createSecret);

  document.getElementById("resetBtn")
    .addEventListener("click", resetView);

  document.getElementById("copyBtn")
    .addEventListener("click", copyURL);

  document.getElementById("revealBtn")
    .addEventListener("click", revealFromInput);

  document.getElementById("themeToggle")
    .addEventListener("click", toggleTheme);

  // Checkbox → habilita max views
  const multiRead = document.getElementById("multiReadInput");
  const viewsInput = document.getElementById("viewsInput");

  multiRead.addEventListener("change", () => {
    viewsInput.disabled = !multiRead.checked;
  });
});
