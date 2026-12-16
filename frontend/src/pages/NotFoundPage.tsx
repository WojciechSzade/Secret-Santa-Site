import { Link } from 'react-router'

export function NotFoundPage() {
  return (
    <div className="flex flex-col gap-4 py-16">
      <h1 className="font-display text-4xl font-semibold">Page not found</h1>
      <p className="text-pine-800">
        This page doesn't exist. Maybe the elves moved it.
      </p>
      <Link
        to="/"
        className="font-medium text-cranberry-600 underline underline-offset-4 hover:text-cranberry-500"
      >
        Back to the home page
      </Link>
    </div>
  )
}
