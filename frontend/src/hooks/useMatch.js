
import { useEffect, useState } from 'react'
import { api, API_BASE } from '../services/api'

export function useMatch() {
  const [s, set] = useState({
    balls: [],
    chat: [],
    online: false,
    tick: 0
  })

  useEffect(() => {
    let ws
    let timer
    let last = 0
    let stopped = false

    const connect = async () => {
      try {
        // Fetch existing balls when the page loads
        const [ballData, chatData] = await Promise.all([
          api('/matches/demo/balls'),
          api('/matches/demo/chat')
        ])

        if (stopped) return

        const ordered = [...(ballData.balls || [])]
          .sort((a, b) => b.seq - a.seq)

        last = ordered[0]?.seq || 0

        set(p => ({
          ...p,
          balls: ordered.slice(0, 60),
          chat: chatData.messages || []
        }))

      } catch (error) {
        if (!stopped) {
          timer = setTimeout(connect, 3000)
        }
        return
      }

      if (stopped) return

      // Connect to the deployed backend WebSocket
      const wsBase = API_BASE.replace(/^http/, 'ws')

      ws = new WebSocket(
        `${wsBase}/ws?matchId=demo&since=${last}`
      )

      ws.onopen = () => {
        set(p => ({ ...p, online: true }))
      }

      ws.onclose = () => {
        if (!stopped) {
          set(p => ({ ...p, online: false }))
          timer = setTimeout(connect, 3000)
        }
      }

      ws.onerror = () => ws.close()

      ws.onmessage = e => {
        const m = JSON.parse(e.data)

        if (m.type === 'ball') {
          last = Math.max(last, m.seq)

          set(p => ({
            ...p,
            balls: [m, ...p.balls]
              .sort((a, b) => b.seq - a.seq)
              .slice(0, 60),
            tick: p.tick + (
              m.over !== p.balls[0]?.over ? 1 : 0
            )
          }))
        }

        if (m.type === 'commentary') {
          set(p => ({
            ...p,
            balls: p.balls.map(b =>
              b.seq === m.seq
                ? { ...b, commentary: m.text }
                : b
            )
          }))
        }

        if (m.type === 'chat') {
          set(p => ({
            ...p,
            chat: [...p.chat, m].slice(-50)
          }))
        }

        if (m.type === 'leaderboard') {
          set(p => ({ ...p, tick: p.tick + 1 }))
        }
      }
    }

    connect()

    return () => {
      stopped = true
      clearTimeout(timer)
      ws?.close()
    }
  }, [])

  return s
}
