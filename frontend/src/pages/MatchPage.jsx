import { useMatch } from '../hooks/useMatch'
import Scoreboard from '../components/Scoreboard'
import Feed from '../components/Feed'
import Predict from '../components/Predict'
import Talk from '../components/Talk'
export default function MatchPage({ token }) {
  const { balls, chat, online, tick } = useMatch()
  return <><Scoreboard ball={balls[0]} online={online} />
    <div className="grid"><div><Feed balls={balls} /></div><div><Predict token={token} tick={tick} /><Talk token={token} chat={chat} /></div></div></>
}
