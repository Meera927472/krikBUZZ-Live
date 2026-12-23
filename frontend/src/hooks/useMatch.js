import { useEffect, useState } from 'react'
import { api } from '../services/api'
export function useMatch() {
  const [s, set] = useState({ balls: [], chat: [], online: false, tick: 0 })
  useEffect(() => {
    let ws, timer, last, stopped = false
    const connect = async () => {
      try {
        if (last === undefined) last = Math.max(0, (await api('/matches')).matches[0].seq - 30)
        const { messages } = await api('/matches/demo/chat')
        if (stopped) return
        set(p => ({ ...p, chat: messages }))
      } catch { if (!stopped) timer = setTimeout(connect, 2000); return }
      ws = new WebSocket(`${location.protocol === 'https:' ? 'wss' : 'ws'}://${location.host}/ws?matchId=demo&since=${last}`)
      ws.onopen = () => set(p => ({ ...p, online: true }))
      ws.onclose = () => { if (!stopped) { set(p => ({ ...p, online: false })); timer = setTimeout(connect, 1000) } }
      ws.onmessage = e => {
        const m = JSON.parse(e.data)
        if (m.type === 'ball') { last = m.seq; set(p => ({ ...p, balls: [m, ...p.balls].slice(0, 60), tick: p.tick + (m.over !== p.balls[0]?.over) })) }
        if (m.type === 'commentary') set(p => ({ ...p, balls: p.balls.map(b => b.seq === m.seq ? { ...b, commentary: m.text } : b) }))
        if (m.type === 'chat') set(p => ({ ...p, chat: [...p.chat, m].slice(-50) }))
        if (m.type === 'leaderboard') set(p => ({ ...p, tick: p.tick + 1 }))
      }
    }
    connect()
    return () => { stopped = true; clearTimeout(timer); ws?.close() }
  }, [])
  return s
}
