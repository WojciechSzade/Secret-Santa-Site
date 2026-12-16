import { screen } from '@testing-library/react'
import { http, HttpResponse } from 'msw'
import { createMemoryRouter } from 'react-router'
import { RouterProvider } from 'react-router/dom'
import { describe, expect, it } from 'vitest'

import { routes } from './routes'
import { renderWithQueryClient } from './test/render'
import { server } from './test/server'

function renderAt(path: string) {
  const router = createMemoryRouter(routes, { initialEntries: [path] })
  renderWithQueryClient(<RouterProvider router={router} />)
}

describe('routes', () => {
  it('renders the home page at /', async () => {
    server.use(
      http.get('/api/health', () =>
        HttpResponse.json({ status: 'ok', database: 'ok' }),
      ),
    )
    renderAt('/')

    expect(
      await screen.findByRole('heading', { level: 1, name: 'Secret Santa' }),
    ).toBeVisible()
  })

  it('renders the not found page for unknown paths', async () => {
    renderAt('/no-such-page')

    expect(
      await screen.findByRole('heading', { name: 'Page not found' }),
    ).toBeVisible()
  })
})
