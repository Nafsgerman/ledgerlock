import { useEffect, useState } from "react";

export default function App() {
  const [health, setHealth] = useState<string>("checking…");

  useEffect(() => {
    fetch("/api/health")
      .then((r) => r.json())
      .then((d) => setHealth(`ok · ClickHouse ${d.clickhouse}`))
      .catch(() => setHealth("backend unreachable"));
  }, []);

  return (
    <main className="min-h-screen bg-zinc-950 text-zinc-100 p-10">
      <h1 className="text-3xl font-semibold">Ledgerlock</h1>
      <p className="mt-2 text-zinc-400">Backend: {health}</p>
    </main>
  );
}