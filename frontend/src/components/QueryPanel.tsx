import { useState } from 'react'

export function QueryPanel({ onQuery }: { onQuery: (q: string) => void }) {
  const [query, setQuery] = useState('')
  return (
    <div className="query-panel">
      <input
        placeholder="e.g., Show inactive sites in Cagayan"
        value={query}
        onChange={e => setQuery(e.target.value)}
      />
      <button onClick={() => onQuery(query)}>Run Query</button>
    </div>
  )
}