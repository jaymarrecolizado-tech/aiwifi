export interface WifiSite {
  id: number
  site_id: string
  site_name?: string
  latitude?: number
  longitude?: number
  status?: string
  last_checked?: string
  extra_data?: Record<string, any>
}