export default function Scoreboard({ ball, online }) {
  if (!ball) return <p role="status">Waiting for the first ball…</p>
  const s = ball.score
  return <section className="score">
    <p>Chennai Strikers v Mumbai Mariners, innings {ball.innings}</p>
    <strong aria-live="polite">{s.runs}/{s.wickets}</strong>
    <p>{s.overs} overs, run rate {s.run_rate}</p>
    {!online && <p role="alert">Reconnecting. Missed balls will appear.</p>}
  </section>
}
