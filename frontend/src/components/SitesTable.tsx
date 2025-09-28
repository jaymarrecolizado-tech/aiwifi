import { useMemo, useState } from 'react'
import { WifiSite } from '../types'

export function SitesTable({ sites }: { sites: WifiSite[] }) {
  const [q, setQ] = useState('')
  const filtered = useMemo(() => {
    const term = q.toLowerCase()
    if (!term) return sites
    return sites.filter(s => (
      (s.site_id || '').toLowerCase().includes(term) ||
      (s.site_name || '').toLowerCase().includes(term) ||
      (s.status || '').toLowerCase().includes(term) ||
      (s.extra_data?.province || '').toLowerCase().includes(term)
    ))
  }, [sites, q])

  return (
    <div>
      <div className="table-controls">
        <input placeholder="Search" value={q} onChange={e => setQ(e.target.value)} />
      </div>
      <table className="sites-table">
        <thead>
          <tr>
            <th>Site ID</th>
            <th>Name</th>
            <th>Status</th>
            <th>Latitude</th>
            <th>Longitude</th>
            <th>Province</th>
            <th>Last Checked</th>
          </tr>
        </thead>
        <tbody>
          {filtered.map(s => (
            <tr key={s.id}>
              <td>{s.site_id}</td>
              <td>{s.site_name}</td>
              <td>{s.status}</td>
              <td>{s.latitude}</td>
              <td>{s.longitude}</td>
              <td>{s.extra_data?.province}</td>
              <td>{s.last_checked}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}