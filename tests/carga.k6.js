// Carga da demonstração estática: p95 e erro sob teto (k6 gratuito).
// O servidor MCP é stdio local, sem superfície HTTP para carga de rede.
import http from "k6/http";
import { check } from "k6";

export const options = {
  vus: 5,
  duration: "20s",
  thresholds: {
    http_req_duration: ["p(95)<300", "p(99)<600"],
    http_req_failed: ["rate<0.05"],
  },
};

export default function () {
  const resposta = http.get("https://manoelvictord.github.io/pasta-sem-fuga-mcp/");
  check(resposta, { "sem 5xx": (r) => r.status < 500 });
}
