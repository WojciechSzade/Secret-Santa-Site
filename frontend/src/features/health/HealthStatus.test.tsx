import { screen, waitFor } from '@testing-library/react'
import { http, HttpResponse } from 'msw'
import { describe, expect, it } from 'vitest'

import type { HealthResponse } from '../../api/generated'
import { renderWithQueryClient } from '../../test/render'
import { server } from '../../test/server'
import { HealthStatus } from './HealthStatus'

async function renderLoaded() {
  renderWithQueryClient(<HealthStatus />)
  await waitFor(() => {
    expect(screen.queryByText('Checking…')).not.toBeInTheDocument()
  })
}

/** The status shown next to a service name (the `<dd>` paired with its `<dt>`). */
function statusOf(service: string) {
  return screen.getByText(service, { selector: 'dt' }).nextElementSibling
}

function respondWith(body: HealthResponse, status: number) {
  server.use(http.get('/api/health', () => HttpResponse.json(body, { status })))
}

describe('HealthStatus', () => {
  it('shows both services operational when the API and the database respond', async () => {
    respondWith({ status: 'ok', database: 'ok' }, 200)
    await renderLoaded()

    expect(statusOf('API')).toHaveTextContent('Operational')
    expect(statusOf('Database')).toHaveTextContent('Operational')
  })

  it('shows the database as unavailable when the API reports it down', async () => {
    respondWith({ status: 'unavailable', database: 'unavailable' }, 503)
    await renderLoaded()

    expect(statusOf('API')).toHaveTextContent('Operational')
    expect(statusOf('Database')).toHaveTextContent('Unavailable')
  })

  it.each([
    ['the network fails', () => HttpResponse.error()],
    ['the proxy answers 502', () => new HttpResponse(null, { status: 502 })],
  ])('shows the API as unavailable when %s', async (_, response) => {
    server.use(http.get('/api/health', response))
    await renderLoaded()

    expect(statusOf('API')).toHaveTextContent('Unavailable')
    expect(statusOf('Database')).toHaveTextContent('Unknown')
  })
})
