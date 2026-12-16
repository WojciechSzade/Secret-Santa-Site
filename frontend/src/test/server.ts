import { setupServer } from 'msw/node'

/** Mock API for tests. Each test declares the responses it needs with `server.use(...)`. */
export const server = setupServer()
