import axios from 'axios'
import { WifiSite } from './types'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

export async function fetchSites(params: { status?: string; province?: string } = {}): Promise<WifiSite[]> {
  const url = new URL(`${API_BASE}/sites`)
  if (params.status) url.searchParams.set('status', params.status)
  if (params.province) url.searchParams.set('province', params.province)
  const res = await axios.get(url.toString())
  return res.data
}

export async function fetchQuery(query: string): Promise<WifiSite[]> {
  const res = await axios.post(`${API_BASE}/query`, { query })
  return res.data
}

export async function downloadReport(format: 'csv'|'excel'|'pdf', params: { status?: string; province?: string } = {}) {
  const url = new URL(`${API_BASE}/report`)
  url.searchParams.set('format', format)
  if (params.status) url.searchParams.set('status', params.status)
  if (params.province) url.searchParams.set('province', params.province)
  const res = await axios.get(url.toString(), { responseType: 'blob' })
  const blob = new Blob([res.data])
  const link = document.createElement('a')
  const filename = format === 'csv' ? 'wifi_sites_report.csv' : format === 'excel' ? 'wifi_sites_report.xlsx' : 'wifi_sites_report.pdf'
  link.href = URL.createObjectURL(blob)
  link.download = filename
  document.body.appendChild(link)
  link.click()
  link.remove()
}

export async function syncData(): Promise<{ inserted: number; updated: number; processed: number }> {
  const res = await axios.post(`${API_BASE}/sync`)
  return res.data
}