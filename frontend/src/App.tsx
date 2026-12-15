import { useEffect, useState } from 'react'
import { getHealth } from './api/client'
import { FanChart } from './components/FanChart'
import { Histogram } from './components/Histogram'
import { ParameterPanel } from './components/ParameterPanel'
import { StatCards } from './components/StatCards'
import './App.css'

export default function App() {
  const [apiStatus, setApiStatus] = useState('checking')

  useEffect(() => {
    getHealth()
      .then((body) => setApiStatus(body.status))
      .catch(() => setApiStatus('offline'))
  }, [])

  return (
    <div className="shell">
      <ParameterPanel />
      <main className="content">
        <header className="page-header">
          <h1>Simulation</h1>
          <span className="keycap">api {apiStatus}</span>
        </header>
        <StatCards />
        <FanChart />
        <Histogram />
      </main>
    </div>
  )
}
