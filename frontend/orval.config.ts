import { defineConfig } from 'orval'

// Typed API client generated from the backend's OpenAPI schema: `npm run generate:api`.
export default defineConfig({
  api: {
    input: './openapi.json',
    output: {
      target: './src/api/generated.ts',
      client: 'react-query',
      httpClient: 'fetch',
      formatter: 'prettier',
    },
  },
})
