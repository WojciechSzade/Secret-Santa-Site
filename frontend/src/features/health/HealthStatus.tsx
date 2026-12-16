import { useHealth } from '../../api/generated'

type ServiceState = 'checking' | 'operational' | 'unavailable' | 'unknown'

const REFRESH_INTERVAL_MS = 30_000

const stateStyles: Record<ServiceState, { label: string; dot: string }> = {
  checking: { label: 'Checking…', dot: 'bg-gold-400 animate-pulse' },
  operational: { label: 'Operational', dot: 'bg-pine-600' },
  unavailable: { label: 'Unavailable', dot: 'bg-cranberry-500' },
  unknown: { label: 'Unknown', dot: 'bg-pine-800/30' },
}

function useServiceStates(): { api: ServiceState; database: ServiceState } {
  const { data, isPending, isError } = useHealth({
    query: { refetchInterval: REFRESH_INTERVAL_MS, retry: false },
  })

  if (isPending) return { api: 'checking', database: 'checking' }
  if (isError) return { api: 'unavailable', database: 'unknown' }

  switch (data.status) {
    case 200:
      return { api: 'operational', database: 'operational' }
    case 503:
      return { api: 'operational', database: 'unavailable' }
    default:
      // Statuses outside the API contract come from the proxy in front of it
      // (e.g. 502 from nginx or Vite when the API process is down).
      return { api: 'unavailable', database: 'unknown' }
  }
}

function ServiceRow({ name, state }: { name: string; state: ServiceState }) {
  const { label, dot } = stateStyles[state]
  return (
    <div className="flex items-center justify-between py-3">
      <dt className="text-pine-800">{name}</dt>
      <dd className="flex items-center gap-2 font-medium">
        <span aria-hidden="true" className={`size-2.5 rounded-full ${dot}`} />
        {label}
      </dd>
    </div>
  )
}

export function HealthStatus() {
  const { api, database } = useServiceStates()

  return (
    <section
      aria-labelledby="health-status-title"
      className="rounded-2xl border border-pine-100 bg-white/70 p-6 shadow-sm"
    >
      <h2
        id="health-status-title"
        className="font-display text-xl font-semibold"
      >
        System status
      </h2>
      <dl className="mt-2 divide-y divide-pine-100">
        <ServiceRow name="API" state={api} />
        <ServiceRow name="Database" state={database} />
      </dl>
    </section>
  )
}
