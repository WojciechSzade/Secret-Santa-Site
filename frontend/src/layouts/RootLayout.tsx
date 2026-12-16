import { Link, Outlet } from 'react-router'

export function RootLayout() {
  return (
    <div className="flex min-h-dvh flex-col">
      <header className="mx-auto w-full max-w-3xl px-6 py-6">
        <Link
          to="/"
          className="font-display text-xl font-semibold text-pine-800"
        >
          Secret Santa
        </Link>
      </header>

      <main className="mx-auto w-full max-w-3xl flex-1 px-6">
        <Outlet />
      </main>

      <footer className="mx-auto w-full max-w-3xl px-6 py-8 text-sm text-pine-800/70">
        Built with FastAPI and React ·{' '}
        <a
          href="https://github.com/WojciechSzade/Secret-Santa-Site"
          className="underline decoration-gold-400 underline-offset-4 hover:text-pine-950"
        >
          Source on GitHub
        </a>
      </footer>
    </div>
  )
}
