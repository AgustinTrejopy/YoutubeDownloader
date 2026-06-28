"use strict";

// Estado de UI minimo (no se mezcla con estado de descarga del backend).
const state = {
  info: null,
  mediaType: "video",
  pollTimer: null,
};

const $ = (id) => document.getElementById(id);

const els = {
  url: $("url"),
  analyzeBtn: $("analyze-btn"),
  options: $("options"),
  typeToggle: $("type-toggle"),
  quality: $("quality"),
  folder: $("folder"),
  downloadBtn: $("download-btn"),
  emptyState: $("empty-state"),
  videoCard: $("video-card"),
  thumb: $("thumb"),
  title: $("video-title"),
  channel: $("video-channel"),
  duration: $("video-duration"),
  progressArea: $("progress-area"),
  progressFill: $("progress-fill"),
  progressState: $("progress-state"),
  progressPercent: $("progress-percent"),
  progressSpeed: $("progress-speed"),
  progressEta: $("progress-eta"),
  successCard: $("success-card"),
  successPath: $("success-path"),
  openFolderBtn: $("open-folder-btn"),
  toast: $("toast"),
};

// -- Helpers ----------------------------------------------------------------
function show(el) { el.classList.remove("hidden"); }
function hide(el) { el.classList.add("hidden"); }

function toast(message, kind = "error") {
  els.toast.textContent = message;
  els.toast.className = `toast toast--${kind}`;
  setTimeout(() => hide(els.toast), 3500);
}

function formatDuration(seconds) {
  if (!seconds) return "";
  const m = Math.floor(seconds / 60);
  const s = seconds % 60;
  return `Duracion: ${m}:${String(s).padStart(2, "0")}`;
}

async function postJson(path, body) {
  const res = await fetch(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const msg = data?.detail?.message || "Ocurrio un error.";
    throw new Error(msg);
  }
  return data;
}

// -- Selector de calidad ----------------------------------------------------
function populateQuality() {
  els.quality.innerHTML = "";
  const opts =
    state.mediaType === "video"
      ? (state.info?.video_qualities || []).map((q) => [q.height, q.label])
      : (state.info?.audio_bitrates || []).map((b) => [b, `${b} kbps`]);
  if (opts.length === 0) {
    els.quality.innerHTML = '<option value="">No disponible</option>';
    return;
  }
  for (const [value, label] of opts) {
    const o = document.createElement("option");
    o.value = value;
    o.textContent = label;
    els.quality.appendChild(o);
  }
}

// -- Analizar ---------------------------------------------------------------
async function analyze() {
  const url = els.url.value.trim();
  if (!url) { toast("Pega una URL primero.", "warning"); return; }

  els.analyzeBtn.disabled = true;
  els.analyzeBtn.textContent = "Analizando...";
  resetResults();
  try {
    const info = await postJson("/analyze", { url });
    state.info = info;
    renderVideo(info);
    populateQuality();
    show(els.options);
    if (!info.ffmpeg_available) {
      toast("ffmpeg no detectado: las descargas pueden fallar.", "warning");
    }
  } catch (err) {
    toast(err.message);
  } finally {
    els.analyzeBtn.disabled = false;
    els.analyzeBtn.textContent = "Analizar";
  }
}

function renderVideo(info) {
  hide(els.emptyState);
  els.title.textContent = info.title;
  els.channel.textContent = info.channel ? `Canal: ${info.channel}` : "";
  els.duration.textContent = formatDuration(info.duration);
  if (info.thumbnail) {
    els.thumb.src = info.thumbnail;
    show(els.thumb);
  } else {
    hide(els.thumb);
  }
  show(els.videoCard);
}

// -- Descargar --------------------------------------------------------------
async function download() {
  if (!state.info) return;
  const quality = parseInt(els.quality.value, 10);
  if (!quality) { toast("Elegi una calidad valida.", "warning"); return; }

  const folder = els.folder.value.trim();
  if (folder) localStorage.setItem("lastFolder", folder);

  setDownloading(true);
  hide(els.successCard);
  try {
    const { job_id } = await postJson("/download", {
      url: state.info ? els.url.value.trim() : "",
      media_type: state.mediaType,
      quality,
      output_folder: folder || null,
    });
    pollStatus(job_id);
  } catch (err) {
    toast(err.message);
    setDownloading(false);
  }
}

function pollStatus(jobId) {
  show(els.progressArea);
  clearInterval(state.pollTimer);
  state.pollTimer = setInterval(async () => {
    try {
      const res = await fetch(`/status/${jobId}`);
      const info = await res.json();
      if (!res.ok) throw new Error(info?.detail?.message || "Error de estado.");
      updateProgress(info);
      if (info.state === "done") {
        finishDownload(info);
      } else if (info.state === "error") {
        clearInterval(state.pollTimer);
        setDownloading(false);
        hide(els.progressArea);
        toast(info.message || "Fallo la descarga.");
      }
    } catch (err) {
      clearInterval(state.pollTimer);
      setDownloading(false);
      toast(err.message);
    }
  }, 500);
}

function updateProgress(info) {
  els.progressFill.style.width = `${info.percent || 0}%`;
  els.progressPercent.textContent = `${Math.round(info.percent || 0)}%`;
  els.progressState.textContent = info.message || info.state;
  els.progressSpeed.textContent = info.speed || "";
  els.progressEta.textContent = info.eta ? `ETA ${info.eta}` : "";
}

function finishDownload(info) {
  clearInterval(state.pollTimer);
  setDownloading(false);
  hide(els.progressArea);
  els.successPath.textContent = info.file_path || "";
  els.openFolderBtn.dataset.path = info.file_path || "";
  show(els.successCard);
  toast("Archivo descargado.", "success");
}

async function openFolder() {
  try {
    await postJson("/open-folder", { path: els.openFolderBtn.dataset.path || null });
  } catch (err) {
    toast(err.message);
  }
}

// -- Estado de UI -----------------------------------------------------------
function setDownloading(on) {
  els.downloadBtn.disabled = on;
  els.analyzeBtn.disabled = on;
  els.downloadBtn.textContent = on ? "Descargando..." : "Descargar";
}

function resetResults() {
  hide(els.successCard);
  hide(els.progressArea);
  clearInterval(state.pollTimer);
}

// -- Eventos ----------------------------------------------------------------
function init() {
  els.analyzeBtn.addEventListener("click", analyze);
  els.url.addEventListener("keydown", (e) => { if (e.key === "Enter") analyze(); });
  els.downloadBtn.addEventListener("click", download);
  els.openFolderBtn.addEventListener("click", openFolder);

  els.typeToggle.addEventListener("click", (e) => {
    const btn = e.target.closest(".toggle-btn");
    if (!btn) return;
    state.mediaType = btn.dataset.type;
    els.typeToggle.querySelectorAll(".toggle-btn").forEach((b) =>
      b.classList.toggle("is-active", b === btn)
    );
    populateQuality();
  });

  const last = localStorage.getItem("lastFolder");
  if (last) els.folder.value = last;
}

init();
