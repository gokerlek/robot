import { useState, useEffect, useRef } from 'react'
import ConnectionStatus from './components/ConnectionStatus'
import JointControl from './components/JointControl'

const ROS_URL = 'ws://localhost:9090'

export default function App() {
  const rosRef = useRef(null)
  const roslibRef = useRef(null)
  const [status, setStatus] = useState('disconnected')
  const [currentPositions, setCurrentPositions] = useState({})
  const [log, setLog] = useState([])

  function addLog(msg) {
    setLog(prev => [...prev.slice(-49), `${new Date().toLocaleTimeString()} — ${msg}`])
  }

  async function connect() {
    if (rosRef.current) rosRef.current.close()
    setStatus('connecting')

    try {
      // window.ROSLIB — index.html'de script tag ile yüklendi
      const ROSLIB = window.ROSLIB
      if (!ROSLIB || !ROSLIB.Ros) throw new Error('window.ROSLIB bulunamadı')
      roslibRef.current = ROSLIB
      addLog('Bağlantı kuruluyor...')

      const ros = new ROSLIB.Ros({ url: ROS_URL })
      rosRef.current = ros

      ros.on('connection', () => {
        setStatus('connected')
        addLog('ROS2 bağlantısı kuruldu.')
        subscribeJointStates(ros, ROSLIB)
      })
      ros.on('error', (err) => {
        setStatus('error')
        addLog(`Hata: ${err}`)
      })
      ros.on('close', () => {
        setStatus('disconnected')
        addLog('Bağlantı kesildi.')
      })
    } catch (err) {
      setStatus('error')
      addLog(`Roslib yüklenemedi: ${err.message}`)
    }
  }

  function disconnect() {
    rosRef.current?.close()
    rosRef.current = null
  }

  function subscribeJointStates(ros, ROSLIB) {
    const sub = new ROSLIB.Topic({
      ros,
      name: '/joint_states',
      messageType: 'sensor_msgs/msg/JointState',
    })
    sub.subscribe(msg => {
      const positions = {}
      msg.name.forEach((name, i) => { positions[name] = msg.position[i] })
      setCurrentPositions(positions)
    })
  }

  function sendJointCommand(jointNames, positions) {
    if (!rosRef.current || !roslibRef.current || status !== 'connected') return
    const ROSLIB = roslibRef.current

    // /joint_states'e direkt publish → RViz2'de robot hareket eder
    const pub = new ROSLIB.Topic({
      ros: rosRef.current,
      name: '/joint_cmd',
      messageType: 'sensor_msgs/msg/JointState',
    })
    pub.publish(new ROSLIB.Message({
      header: { stamp: { sec: 0, nanosec: 0 }, frame_id: '' },
      name: jointNames,
      position: positions,
      velocity: jointNames.map(() => 0),
      effort: jointNames.map(() => 0),
    }))
    addLog(`Gönderildi: [${positions.map(p => ((p * 180) / Math.PI).toFixed(1)).join(', ')}]°`)
  }

  useEffect(() => () => rosRef.current?.close(), [])

  return (
    <div className="app">
      <header className="app-header">
        <h1>Robot Arm — Kontrol Paneli</h1>
        <span className="app-subtitle">6 Eksenli Masa Üstü Robot</span>
      </header>

      <main className="app-main">
        <div className="left-col">
          <ConnectionStatus
            status={status}
            url={ROS_URL}
            onConnect={connect}
            onDisconnect={disconnect}
          />
          <div className="card log-card">
            <h2>Log</h2>
            <div className="log-list">
              {log.length === 0
                ? <span className="log-empty">Henüz log yok</span>
                : log.slice().reverse().map((l, i) => (
                    <div key={i} className="log-entry">{l}</div>
                  ))
              }
            </div>
          </div>
        </div>

        <div className="right-col">
          <JointControl
            connected={status === 'connected'}
            currentPositions={currentPositions}
            onSendCommand={sendJointCommand}
          />
        </div>
      </main>
    </div>
  )
}
