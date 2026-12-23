export default function Feed({ balls }) {
  return <ol className="feed">{balls.map(b => <li key={b.seq}>
    <span className={'dot r' + (b.wicket ? 'W' : b.runs)}>{b.wicket ? 'W' : b.extra || b.runs}</span>
    <span>{b.commentary || `${b.bowler} to ${b.batter}`}</span></li>)}</ol>
}
