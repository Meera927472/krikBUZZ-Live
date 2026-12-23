import { useEffect, useState } from 'react'
import { api } from '../services/api'
export default function Predict({ token, tick }) {
  const [next, setNext] = useState(), [rows, setRows] = useState([]), [note, setNote] = useState('')
  useEffect(() => {
    api('/matches').then(d => setNext(d.matches[0].next)).catch(e => setNote(e.message))
    api('/matches/demo/leaderboard').then(d => setRows(d.leaderboard)).catch(e => setNote(e.message))
  }, [tick])
  const pick = bucket => api('/matches/demo/predictions', { ...next, bucket }, token)
    .then(() => setNote(`Saved ${bucket} for over ${next.over}`)).catch(e => setNote(e.message))
  return <section><h2>{next ? `Runs in over ${next.over}?` : 'Loading…'}</h2>
    {next && ['0-5', '6-10', '11+'].map(b => <button key={b} onClick={() => pick(b)}>{b}</button>)}
    <p role="status">{note}</p><h2>Leaderboard</h2>
    {rows.length ? <ol>{rows.map((r, i) => <li key={i}>{r.name}: {r.points}</li>)}</ol> : <p>No predictions yet. Make the first one.</p>}
  </section>
}
