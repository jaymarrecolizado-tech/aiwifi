import { MapContainer, TileLayer, CircleMarker, Popup } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'
import { WifiSite } from '../types'

const statusColor = (status?: string) => {
  switch ((status || '').toLowerCase()) {
    case 'active': return 'green'
    case 'inactive': return 'red'
    case 'down': return 'orange'
    default: return 'blue'
  }
}

export function MapView({ sites, center }: { sites: WifiSite[]; center: [number, number] }) {
  return (
    <MapContainer center={center} zoom={6} style={{ height: '100%', width: '100%' }}>
      <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
      {sites.filter(s => s.latitude && s.longitude).map(s => (
        <CircleMarker key={s.id} center={[s.latitude!, s.longitude!]} radius={8} pathOptions={{ color: statusColor(s.status), fillColor: statusColor(s.status), fillOpacity: 0.6 }}>
          <Popup>
            <div>
              <strong>{s.site_name || s.site_id}</strong><br />
              Status: {s.status || 'N/A'}<br />
              Lat/Lng: {s.latitude}, {s.longitude}<br />
              Province: {s.extra_data?.province || 'N/A'}
            </div>
          </Popup>
        </CircleMarker>
      ))}
    </MapContainer>
  )
}