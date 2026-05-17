import { useEffect, useState } from 'react';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';

export default function DashboardPage() {
  const [detection, setDetection] = useState(null);

  useEffect(() => {
    const data = localStorage.getItem('lastDetection');
    if (data) {
      setDetection(JSON.parse(data));
    }
  }, []);

  // You’ll need to decide how to map detection coordinates to markers.
  // This is placeholder logic.
  const markers = detection?.detected_objects?.map((obj, idx) => ({
    position: [51.505 + idx * 0.001, -0.09],
    name: obj.object,
    confidence: obj.confidence,
  })) || [];

  return (
    <div className="p-4">
      <h2 className="text-2xl mb-4">Detection Results</h2>
      {detection && (
        <p className="mb-4">Threat Level: {detection.threat_level}</p>
      )}
      <MapContainer center={[51.505, -0.09]} zoom={13} className="h-[400px]">
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        {markers.map((m) => (
          <Marker key={m.name + m.position} position={m.position}>
            <Popup>{m.name} ({m.confidence})</Popup>
          </Marker>
        ))}
      </MapContainer>
    </div>
  );
}