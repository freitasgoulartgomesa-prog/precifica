// Ponte local WhatsApp Web <-> pipeline Python. NÃO exposta à rede: escuta só em 127.0.0.1.
// 1ª execução: imprime um QR no terminal -> WhatsApp > Aparelhos conectados > Conectar. Sessão salva em ./auth (gitignored).
// AVISO: automação via WhatsApp Web viola os Termos do WhatsApp; risco de banimento é do número usado. Use chip dedicado.
const http = require("http");
const pino = require("pino");
const qrcode = require("qrcode-terminal");
const { default: makeWASocket, useMultiFileAuthState, DisconnectReason, fetchLatestBaileysVersion } = require("@whiskeysockets/baileys");

const PORT = Number(process.env.WA_BRIDGE_PORT || 3789);
const queue = [];            // mensagens recebidas, drenadas por GET /inbound
let sock = null, connected = false;

const kindOf = (m) => {
  if (!m) return "other";
  if (m.conversation || m.extendedTextMessage) return "text";
  if (m.audioMessage) return "audio";
  if (m.imageMessage) return "image";
  if (m.videoMessage) return "video";
  if (m.stickerMessage) return "sticker";
  return "other";
};
const textOf = (m) => (m.conversation || (m.extendedTextMessage && m.extendedTextMessage.text) || "");
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function start() {
  const { state, saveCreds } = await useMultiFileAuthState("./auth");
  const { version } = await fetchLatestBaileysVersion();
  sock = makeWASocket({ version, auth: state, logger: pino({ level: "silent" }), markOnlineOnConnect: false });
  sock.ev.on("creds.update", saveCreds);
  sock.ev.on("connection.update", ({ connection, lastDisconnect, qr }) => {
    if (qr) { console.log("\nEscaneie o QR com o WhatsApp do número DEDICADO:\n"); qrcode.generate(qr, { small: true }); }
    if (connection === "open") { connected = true; console.log("WhatsApp conectado."); }
    if (connection === "close") {
      connected = false;
      const code = lastDisconnect && lastDisconnect.error && lastDisconnect.error.output && lastDisconnect.error.output.statusCode;
      if (code === DisconnectReason.loggedOut) { console.log("Sessão encerrada no celular. Apague ./auth e reconecte."); process.exit(1); }
      setTimeout(start, 3000);
    }
  });
  sock.ev.on("messages.upsert", ({ messages, type }) => {
    if (type !== "notify") return;
    for (const msg of messages) {
      const jid = msg.key.remoteJid || "";
      if (msg.key.fromMe || !jid.endsWith("@s.whatsapp.net") && !jid.endsWith("@lid")) continue;   // ignora grupos/status
      // contas novas podem vir como @lid; o número real vem em senderPn/remoteJidAlt quando disponível
      const pn = msg.key.senderPn || msg.key.remoteJidAlt || (jid.endsWith("@s.whatsapp.net") ? jid : "");
      if (!pn) continue;
      const m = msg.message || {};
      queue.push({ phone: pn.split("@")[0].split(":")[0], text: textOf(m), kind: kindOf(m),
                   ts: Number(msg.messageTimestamp) || Math.floor(Date.now() / 1000), jid });
    }
  });
}

const server = http.createServer(async (req, res) => {
  const json = (code, obj) => { res.writeHead(code, { "Content-Type": "application/json" }); res.end(JSON.stringify(obj)); };
  try {
    if (req.method === "GET" && req.url === "/status") return json(200, { connected });
    if (req.method === "GET" && req.url === "/inbound") return json(200, queue.splice(0, queue.length));
    if (req.method === "POST" && req.url === "/send") {
      let body = ""; for await (const c of req) body += c;
      const { phone, text } = JSON.parse(body);
      if (!connected) return json(503, { error: "não conectado" });
      if (!/^\d{12,13}$/.test(phone) || !text) return json(400, { error: "payload inválido" });
      const jid = phone + "@s.whatsapp.net";
      await sock.presenceSubscribe(jid);
      await sock.sendPresenceUpdate("composing", jid);           // "digitando..." humanizado
      await sleep(2000 + Math.min(text.length * 25, 6000));
      await sock.sendPresenceUpdate("paused", jid);
      await sock.sendMessage(jid, { text });
      return json(200, { ok: true });
    }
    json(404, { error: "not found" });
  } catch (e) { json(500, { error: String(e) }); }
});
server.listen(PORT, "127.0.0.1", () => console.log(`bridge em http://127.0.0.1:${PORT}`));
start();
