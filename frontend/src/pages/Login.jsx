import { useState } from 'react'
import { api } from '../services/api'
export default function Login({ onDone }) {
  const [isNew, setNew] = useState(false), [err, setErr] = useState('')
  const submit = e => { e.preventDefault(); api(isNew ? '/auth/signup' : '/auth/login', Object.fromEntries(new FormData(e.target))).then(onDone).catch(x => setErr(x.message)) }
  return <section><h2>{isNew ? 'Create your account' : 'Log in to watch'}</h2>
    <form className="stack" onSubmit={submit}>
      {isNew && <input name="name" aria-label="Name" placeholder="Name" required />}
      <input name="email" type="email" aria-label="Email" placeholder="Email" required />
      <input name="password" type="password" aria-label="Password" placeholder="Password" minLength={6} required />
      <button>{isNew ? 'Sign up' : 'Log in'}</button></form>
    <p role="alert">{err}</p>
    <button onClick={() => setNew(!isNew)}>{isNew ? 'I have an account' : 'Create an account'}</button></section>
}
