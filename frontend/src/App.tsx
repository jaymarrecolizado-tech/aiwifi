import { useEffect, useMemo, useState } from 'react'
import { MapView } from './components/MapView'
import { SitesTable } from './components/SitesTable'
import { QueryPanel } from './components/QueryPanel'
import { fetchSites, fetchQuery, downloadReport, syncData } from './api'
import { WifiSite } from './types'

export default function App() {
  const [sites, setSites] = useState<WifiSite[]>([])
  const [statusFilter, setStatusFilter] = useState<string>('')
  const [provinceFilter, setProvinceFilter] = useState<string>('')
  const [loading, setLoading] = useState<boolean>(false)
  const [error, setError] = useState<string>('')

  const statusCounts = useMemo(() => {
    const total = sites.length
    const active = sites.filter(s => (s.status || '').toLowerCase() === 'active').length
    const inactive = sites.filter(s => (s.status || '').toLowerCase() === 'inactive').length
    const down = sites.filter(s => (s.status || '').toLowerCase() === 'down').length
    const other = total - active - inactive - down
    return { total, active, inactive, down, other }
  }, [sites])

  const loadSites = async () => {
    setLoading(true)
    setError('')
    try {
      const data = await fetchSites({ status: statusFilter || undefined, province: provinceFilter || undefined })
      setSites(data)
    } catch (e: any) {
      setError(e?.message || 'Failed to load sites')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadSites()
  }, [])

  const onQuery = async (q: string) => {
    setLoading(true)
    setError('')
    try {
      const data = await fetchQuery(q)
      setSites(data)
    } catch (e: any) {
      setError(e?.message || 'Query failed')
    } finally {
      setLoading(false)
    }
  }

  const mapCenter = useMemo(() => {
    if (sites.length > 0 && sites[0].latitude && sites[0].longitude) {
      return [sites[0].latitude!, sites[0].longitude!] as [number, number]
    }
    return [14.5995, 120.9842] as [number, number] // Manila default
  }, [sites])

  const exportReport = async (format: 'csv' | 'excel' | 'pdf') => {
    try {
      await downloadReport(format, { status: statusFilter || undefined, province: provinceFilter || undefined })
    } catch (e: any) {
      alert(e?.message || 'Failed to download report')
    }
  }

  const onSync = async () => {
    setLoading(true)
    setError('')
    try {
      const res = await syncData()
      await loadSites()
      alert(`Sync completed. Inserted: ${res.inserted}, Updated: ${res.updated}, Processed: ${res.processed}`)
    } catch (e: any) {
      setError(e?.message || 'Sync failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <header>
        <h1>AI Wi-Fi Dashboard</h1>
        <div className="status-legend" aria-label="Status legend">
          <div className="legend-item"><span className="legend-dot legend-green" />Active {statusCounts.active}</div>
          <div className="legend-item"><span className="legend-dot legend-red" />Inactive {statusCounts.inactive}</div>
          <div className="legend-item"><span className="legend-dot legend-orange" />Down {statusCounts.down}</div>
          <div className="legend-item"><span className="legend-dot legend-blue" />Other {statusCounts.other}</div>
          <div className="legend-total" title="Total sites">Total {statusCounts.total}</div>
        </div>
      </header>
      <section className="controls">
        <div className="filters">
          <input placeholder="Status (e.g., active)" value={statusFilter} onChange={e => setStatusFilter(e.target.value)} />
          <input placeholder="Province (e.g., Cagayan)" value={provinceFilter} onChange={e => setProvinceFilter(e.target.value)} />
          <button onClick={loadSites} disabled={loading}>Apply Filters</button>
          <button onClick={onSync} disabled={loading}>Sync Google Sheet</button>
        </div>
        <div className="exports">
          <button onClick={() => exportReport('csv')}>Export CSV</button>
          <button onClick={() => exportReport('excel')}>Export Excel</button>
          <button onClick={() => exportReport('pdf')}>Export PDF</button>
        </div>
      </section>
      <section className="query">
        <QueryPanel onQuery={onQuery} />
      </section>
      {error && <div className="error">{error}</div>}
      <section className="map-table">
        <div className="map">
          <MapView sites={sites} center={mapCenter} />
        </div>
        <div className="table">
          <SitesTable sites={sites} />
        </div>
      </section>
      {loading && <div className="loading">Loading...</div>}
    </div>
  )
}