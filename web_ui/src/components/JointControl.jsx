import { useState } from 'react'

const JOINTS = [
  { name: 'joint_1', label: 'J1 — Base',    min: -180, max: 180 },
  { name: 'joint_2', label: 'J2 — Omuz',    min:  -90, max:  90 },
  { name: 'joint_3', label: 'J3 — Dirsek',  min:  -90, max:  90 },
  { name: 'joint_4', label: 'J4 — Bilek 1', min: -180, max: 180 },
  { name: 'joint_5', label: 'J5 — Bilek 2', min:  -90, max:  90 },
  { name: 'joint_6', label: 'J6 — Bilek 3', min: -360, max: 360 },
]

function deg2rad(d) { return (d * Math.PI) / 180 }

export default function JointControl({ connected, currentPositions, onSendCommand }) {
  const [targets, setTargets] = useState(
    Object.fromEntries(JOINTS.map(j => [j.name, 0]))
  )

  function handleSlider(name, value) {
    setTargets(prev => ({ ...prev, [name]: Number(value) }))
  }

  function handleSend() {
    const positions = JOINTS.map(j => deg2rad(targets[j.name]))
    onSendCommand(JOINTS.map(j => j.name), positions)
  }

  function handleHome() {
    const zeroed = Object.fromEntries(JOINTS.map(j => [j.name, 0]))
    setTargets(zeroed)
    onSendCommand(JOINTS.map(j => j.name), JOINTS.map(() => 0))
  }

  return (
    <div className="card">
      <h2>Eklem Kontrolü</h2>
      <div className="joints-grid">
        {JOINTS.map(j => {
          const current = currentPositions[j.name]
          const currentDeg = current !== undefined
            ? ((current * 180) / Math.PI).toFixed(1)
            : '—'
          return (
            <div key={j.name} className="joint-row">
              <div className="joint-header">
                <span className="joint-label">{j.label}</span>
                <span className="joint-current">
                  Mevcut: <strong>{currentDeg}°</strong>
                </span>
                <span className="joint-target">
                  Hedef: <strong>{targets[j.name]}°</strong>
                </span>
              </div>
              <input
                type="range"
                min={j.min}
                max={j.max}
                step={0.5}
                value={targets[j.name]}
                disabled={!connected}
                onChange={e => handleSlider(j.name, e.target.value)}
                className="joint-slider"
              />
              <div className="joint-limits">
                <span>{j.min}°</span>
                <span>{j.max}°</span>
              </div>
            </div>
          )
        })}
      </div>
      <div className="joint-actions">
        <button
          className="btn btn-blue"
          disabled={!connected}
          onClick={handleSend}
        >
          Gönder
        </button>
        <button
          className="btn btn-gray"
          disabled={!connected}
          onClick={handleHome}
        >
          Sıfır Pozisyon
        </button>
      </div>
    </div>
  )
}
