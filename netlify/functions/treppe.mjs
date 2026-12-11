// Anonyme Abstimmung "Führungstreppe": je Gerät und Tag eine Stimme (heute, Ziel).
// Gespeichert wird nur eine zufällige Geräte-Kennung und zwei Zahlen von 1 bis 5. Ältere Tage werden gelöscht.
import { getStore } from "@netlify/blobs";

const store = () => getStore({ name: "fuehrungstreppe", region: "eu-central-1", consistency: "strong" });
const today = () => new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Berlin" }).format(new Date());
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });

async function counts(s, day) {
  const { blobs } = await s.list({ prefix: day + "/" });
  const heute = [0, 0, 0, 0, 0], ziel = [0, 0, 0, 0, 0];
  const all = await Promise.all(blobs.map(b => s.get(b.key, { type: "json" })));
  let stimmen = 0;
  for (const v of all) {
    if (!v || (!v.heute && !v.ziel)) continue;
    stimmen++;
    if (v.heute >= 1 && v.heute <= 5) heute[v.heute - 1]++;
    if (v.ziel >= 1 && v.ziel <= 5) ziel[v.ziel - 1]++;
  }
  return { tag: day, stimmen, heute, ziel };
}

export default async (req) => {
  const s = store(), day = today();
  if (req.method === "GET") return json(await counts(s, day));
  if (req.method !== "POST") return json({ fehler: "Methode" }, 405);
  let b; try { b = await req.json(); } catch { return json({ fehler: "Format" }, 400); }
  const id = String(b.id || "");
  const ok = n => n === null || (Number.isInteger(n) && n >= 1 && n <= 5);
  if (!/^[a-z0-9]{8,40}$/.test(id) || !ok(b.heute ?? null) || !ok(b.ziel ?? null)) return json({ fehler: "Eingabe" }, 400);
  await s.setJSON(`${day}/${id}`, { heute: b.heute ?? null, ziel: b.ziel ?? null });
  const { blobs } = await s.list();
  await Promise.all(blobs.filter(x => !x.key.startsWith(day + "/")).map(x => s.delete(x.key)));
  return json(await counts(s, day));
};

export const config = { path: "/api/treppe" };
