export default function ConnectionStatus({ status, url, onConnect, onDisconnect }) {
  const colors = {
    disconnected: '#ef4444',
    connecting:   '#f59e0b',
    connected:    '#22c55e',
    error:        '#ef4444',
  }

  const labels = {
    disconnected: 'Bağlı Değil',
    connecting:   'Bağlanıyor...',
    connected:    'Bağlandı',
    error:        'Hata',
  }

  return (
    <div className="card connection-card">
      <h2>ROS2 Bağlantısı</h2>
      <div className="connection-row">
        <span
          className="status-dot"
          style={{ backgroundColor: colors[status] }}
        />
        <span className="status-label">{labels[status]}</span>
        <span className="status-url">{url}</span>
      </div>
      <div className="connection-buttons">
        {status === 'disconnected' || status === 'error' ? (
          <button className="btn btn-green" onClick={onConnect}>
            Bağlan
          </button>
        ) : (
          <button className="btn btn-red" onClick={onDisconnect}>
            Bağlantıyı Kes
          </button>
        )}
      </div>
    </div>
  )
}
