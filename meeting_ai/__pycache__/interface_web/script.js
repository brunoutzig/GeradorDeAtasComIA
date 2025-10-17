// interface_web/script.js

// Exibe nome do arquivo selecionado
document.getElementById("arquivo").addEventListener("change", function () {
  const fileName = this.files[0]?.name || "Nenhum arquivo selecionado";
  alert("Arquivo selecionado: " + fileName);
});

// Valida antes de enviar
document.getElementById("uploadForm").addEventListener("submit", function (e) {
  const tipo = document.getElementById("tipo").value;
  const arquivo = document.getElementById("arquivo").files[0];

  if (!arquivo) {
    e.preventDefault();
    alert("Por favor, selecione um arquivo.");
    return;
  }

  if (tipo === "audio" && !arquivo.type.startsWith("audio/")) {
    e.preventDefault();
    alert("O tipo selecionado é áudio, mas o arquivo não parece ser de áudio.");
  }

  if (tipo === "texto" && !arquivo.type.startsWith("text/") && !arquivo.name.endsWith(".txt")) {
    e.preventDefault();
    alert("O tipo selecionado é texto, mas o arquivo não parece ser de texto.");
  }
});
