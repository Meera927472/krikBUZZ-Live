import { useState } from 'react'
import MatchPage from './pages/MatchPage.jsx'
import Login from './pages/Login.jsx'
export default function App() {
  const [auth, setAuth] = useState(() => JSON.parse(localStorage.getItem('auth') || 'null'))
  const save = a => { localStorage.setItem('auth', JSON.stringify(a)); setAuth(a) }
  return <main>
    <header><h1>Krikbuzz Live</h1>{auth && <button onClick={() => save(null)}>Log out {auth.user.name}</button>}</header>
    {auth ? <MatchPage token={auth.token} /> : <Login onDone={save} />}
  </main>
}
