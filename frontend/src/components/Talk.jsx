import { useState } from 'react'
import { api } from '../services/api'
function Send({ label, onSend }) {
  const [v, set] = useState(''), [err, setErr] = useState(''), [busy, setBusy] = useState(false)
  const submit = async e => { e.preventDefault(); setBusy(true); setErr(''); try { await onSend(v); set('') } catch (x) { setErr(x.message) } setBusy(false) }
  return <form onSubmit={submit}><input aria-label={label} placeholder={label} value={v} onChange={e => set(e.target.value)} required maxLength={300} />
    <button disabled={busy}>Send</button>{err && <p role="alert">{err}</p>}</form>
}
export default function Talk({ token, chat }) {
  const [answer, setAnswer] = useState('')
  return <><section><h2>Ask the match</h2>
      <Send label="Who is the top scorer?" onSend={async question => setAnswer((await api('/matches/demo/ask', { question }, token)).answer)} />
      <p aria-live="polite">{answer}</p></section>
    <section><h2>Fan chat</h2><ul>{chat.map(m => <li key={m.id}><b>{m.name}</b> {m.text}</li>)}</ul>
      {!chat.length && <p>No messages yet.</p>}
      <Send label="Say something" onSend={text => api('/matches/demo/chat', { text }, token)} /></section></>
}
