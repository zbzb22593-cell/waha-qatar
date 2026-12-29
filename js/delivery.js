import { BUSINESS } from './business.js';

export const COMPANY = BUSINESS.company;

function withTimeout(promise, ms = 12000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), ms);
  return promise(controller.signal).finally(() => clearTimeout(timer));
}

export function haversine(a, b) {
  const R = 6371;
  const dLat = (b.lat - a.lat) * Math.PI / 180;
  const dLng = (b.lng - a.lng) * Math.PI / 180;
  const lat1 = a.lat * Math.PI / 180;
  const lat2 = b.lat * Math.PI / 180;
  const h = Math.sin(dLat / 2) ** 2 + Math.cos(lat1) * Math.cos(lat2) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(h));
}

export function insideQatar(lat, lng) {
  return lat >= 24.3 && lat <= 26.3 && lng >= 50.6 && lng <= 51.9;
}

export async function geocodeAddress(address) {
  const query = String(address || '').trim();
  if (query.length < 8) return null;
  const url = new URL('https://nominatim.openstreetmap.org/search');
  url.searchParams.set('q', `${query}, Qatar`);
  url.searchParams.set('format', 'jsonv2');
  url.searchParams.set('limit', '1');
  url.searchParams.set('countrycodes', 'qa');
  url.searchParams.set('accept-language', 'ar');
  url.searchParams.set('email', BUSINESS.email);
  try {
    const data = await withTimeout((signal) => fetch(url, { signal, headers: { Accept: 'application/json' } }).then((r) => r.json()));
    if (!Array.isArray(data) || !data.length) return null;
    const hit = data[0];
    return { lat: Number(hit.lat), lon: Number(hit.lon), displayName: hit.display_name };
  } catch (error) {
    console.warn('Geocoding failed', error);
    return null;
  }
}

export async function routeDistance(from, to) {
  const url = `https://router.project-osrm.org/route/v1/driving/${from.lng},${from.lat};${to.lng},${to.lat}?overview=false&alternatives=false&steps=false`;
  const data = await withTimeout((signal) => fetch(url, { signal }).then((r) => r.json()));
  if (data.code !== 'Ok' || !data.routes?.length) throw new Error('ROUTE_NOT_FOUND');
  return {
    distanceKm: data.routes[0].distance / 1000,
    durationMin: data.routes[0].duration / 60
  };
}

export async function estimateDelivery(customer) {
  if (!customer || !insideQatar(customer.lat, customer.lng)) throw new Error('OUTSIDE_QATAR');
  try {
    const route = await routeDistance(COMPANY, customer);
    return {
      ...route,
      durationHours: route.durationMin / 60,
      needsScheduling: route.durationMin > 24 * 60,
      source: 'osrm'
    };
  } catch (error) {
    const straight = haversine(COMPANY, customer);
    const distanceKm = straight * 1.35;
    const durationMin = Math.max(12, (distanceKm / 30) * 60);
    return {
      distanceKm,
      durationMin,
      durationHours: durationMin / 60,
      needsScheduling: durationMin > 24 * 60,
      source: 'fallback'
    };
  }
}

export function formatDuration(minutes) {
  const mins = Math.max(0, Math.round(minutes));
  if (mins < 60) return `${mins} دقيقة`;
  const hours = Math.floor(mins / 60);
  const rest = mins % 60;
  return rest ? `${hours} ساعة و${rest} دقيقة` : `${hours} ساعة`;
}
