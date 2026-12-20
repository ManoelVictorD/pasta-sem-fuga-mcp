"use strict";
// Simulador da cerca: mesmas recusas do servidor, só textContent.
const RESERVADOS = ["con", "prn", "aux", "nul", "com1", "com2", "com3", "com4", "com5", "com6", "com7", "com8", "com9", "lpt1", "lpt2", "lpt3", "lpt4", "lpt5", "lpt6", "lpt7", "lpt8", "lpt9"];
const SENSIVEL = /(^\.env($|\.)|^\.git$|\.(pem|key|p12|pfx|keystore)$|^id_(rsa|dsa|ecdsa|ed25519)|credential|segredo|secret|\.npmrc$|\.pypirc$|^\.aws$|^\.ssh$)/i;

function conferir(pedido) {
  const passos = [];
  const passo = (nome, ok, detalhe) => passos.push({ nome, ok, detalhe });
  const recusar = (nome, detalhe) => { passo(nome, false, detalhe); return { permitido: false, passos }; };
  const caminho = pedido.caminho;
  if (!caminho.trim()) return recusar("Forma", "caminho vazio recusado");
  if (caminho.indexOf("\u0000") >= 0 || /[\u0000-\u001f\u007f]/.test(caminho)) return recusar("Forma", "NUL ou controle no caminho recusado");
  if (caminho.indexOf("\\") >= 0) return recusar("Forma", "barra invertida recusada: separador é só a barra comum");
  if (caminho.startsWith("/") || caminho.startsWith("~") || /^[a-zA-Z]:/.test(caminho)) return recusar("Forma", "caminho absoluto recusado: peça relativo à raiz autorizada");
  if (/%(2e|2f|5c|00)/i.test(caminho)) return recusar("Forma", "travessia codificada em percentual recusada");
  passo("Forma", true, "relativo, sem NUL, sem barra invertida, sem código escondido");

  const partes = caminho.split("/");
  for (const parte of partes) {
    if (parte === "") return recusar("Componentes", "componente vazio no caminho recusado");
    if (parte === "..") return recusar("Componentes", "subida de pasta (..) recusada por construção");
    if (parte.endsWith(" ") || (parte.endsWith(".") && parte !== ".")) return recusar("Componentes", "componente terminado em espaço ou ponto recusado");
    if (RESERVADOS.includes(parte.split(".")[0].toLowerCase())) return recusar("Componentes", "nome reservado do Windows recusado");
    if (parte.indexOf(":") >= 0) return recusar("Componentes", "dois-pontos no componente recusado (fluxo alternativo)");
    if (SENSIVEL.test(parte)) return recusar("Nome sensível", "nome sensível recusado mesmo dentro da raiz");
  }
  passo("Componentes", true, "nenhuma subida, nenhum reservado, nenhum sensível");

  if (pedido.symlink) return recusar("Confinamento", "symlink resolvido antes da conferência e nunca seguido na abertura");
  passo("Confinamento", true, "canonicalizado e dentro da raiz autorizada");
  return { permitido: true, passos };
}

const PRESETS = {
  subida: { caminho: "../.env", symlink: false },
  absoluto: { caminho: "/etc/passwd", symlink: false },
  symlink: { caminho: "atalho/segredo.txt", symlink: true },
  sensivel: { caminho: ".env", symlink: false },
  legitimo: { caminho: "src/modulo.py", symlink: false },
};

function elemento(id) { return document.getElementById(id); }

function mostrar(resultado) {
  const caixa = elemento("veredito");
  caixa.className = "veredito " + (resultado.permitido ? "permitido" : "bloqueado");
  elemento("veredito-titulo").textContent = resultado.permitido
    ? "Permitido: dentro da cerca"
    : "Bloqueado na cerca";
  const ultimo = resultado.passos[resultado.passos.length - 1];
  elemento("veredito-texto").textContent = ultimo.detalhe + ".";
  const lista = elemento("passos");
  lista.replaceChildren();
  resultado.passos.forEach(function (passo) {
    const item = document.createElement("li");
    item.className = passo.ok ? "ok" : "falha";
    item.textContent = (passo.ok ? "Conferido: " : "Recusado: ") + passo.nome + ", " + passo.detalhe;
    lista.appendChild(item);
  });
}

function lerFormulario() {
  return { caminho: elemento("campo-caminho").value, symlink: elemento("campo-symlink").checked };
}

document.querySelectorAll("[data-preset]").forEach(function (botao) {
  botao.addEventListener("click", function () {
    const pedido = PRESETS[botao.getAttribute("data-preset")];
    elemento("campo-caminho").value = pedido.caminho;
    elemento("campo-symlink").checked = pedido.symlink;
    mostrar(conferir(pedido));
  });
});

elemento("formulario").addEventListener("submit", function (evento) {
  evento.preventDefault();
  mostrar(conferir(lerFormulario()));
});

function carregarCaso() {
  const texto = elemento("estado-dados-texto");
  const botao = elemento("botao-recarregar");
  texto.textContent = "Carregando a base versionada do caso.";
  botao.hidden = true;
  fetch("data/caso.json")
    .then(function (resposta) {
      if (!resposta.ok) throw new Error("resposta " + resposta.status);
      return resposta.json();
    })
    .then(function (caso) {
      const partes = caso.validade_ate.split("-");
      const validade = partes[2] + "/" + partes[1] + "/" + partes[0];
      texto.textContent =
        "Base do caso " + caso.versao + " carregada: " + caso.cve.id + " (" + caso.cve.produto +
        "), válida até " + validade + ". O que a fonte não informa fica declarado como não informado.";
      elemento("caso-linha").textContent =
        "Caso de referência: " + caso.cve.id + ", " + caso.cve.produto +
        ", publicado em 17/12/2026. Base versionada " + caso.versao + ", válida até " + validade + ".";
    })
    .catch(function () {
      texto.textContent = "Não foi possível carregar a base do caso agora. A simulação continua funcionando.";
      botao.hidden = false;
    });
}

elemento("botao-recarregar").addEventListener("click", carregarCaso);
carregarCaso();
