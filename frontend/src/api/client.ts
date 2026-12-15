// API client. In development, Vite forwards /api/* to the FastAPI server.
// Types mirror backend/app/schemas.py.

export type ModelName = 'gbm' | 'bootstrap'

export interface SimulationRequest {
  tickers: string[]
  weights: number[]
  horizonDays: number
  nPaths: number
  model: ModelName
  seed: number
}

export interface SimulationResult {
  seed: number
}

export async function getHealth(): Promise<{ status: string }> {
  const response = await fetch('/api/health')
  if (!response.ok) throw new Error(`Health check failed: ${response.status}`)
  return response.json()
}

export async function runSimulation(_request: SimulationRequest): Promise<SimulationResult> {
  throw new Error('Not implemented')
}
