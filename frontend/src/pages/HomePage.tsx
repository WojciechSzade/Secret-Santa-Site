import { HealthStatus } from '../features/health/HealthStatus'

const steps = [
  {
    title: 'Create a group',
    description:
      'Give it a name, set a gift budget and pick the day of the exchange.',
  },
  {
    title: 'Add everyone',
    description:
      'Share an invite link or add people yourself. Each person can leave a wishlist.',
  },
  {
    title: 'Draw names',
    description:
      'One click, and everyone gets an email with their person and their wishlist.',
  },
]

export function HomePage() {
  return (
    <div className="flex flex-col gap-16 py-16">
      <section className="flex flex-col gap-6">
        <p className="text-sm font-medium tracking-widest text-cranberry-600 uppercase">
          The classic Christmas gift exchange
        </p>
        <h1 className="font-display text-5xl font-semibold text-pine-950 sm:text-6xl">
          Secret Santa
        </h1>
        <p className="max-w-xl text-lg text-pine-800">
          Everyone in the group draws one person to buy a gift for, and the
          giver stays a secret until the presents are opened. We draw the names
          for you, so nobody, not even the organizer, ever sees who got whom.
        </p>
      </section>

      <section
        aria-labelledby="how-it-works-title"
        className="flex flex-col gap-6"
      >
        <h2
          id="how-it-works-title"
          className="font-display text-2xl font-semibold"
        >
          How it works
        </h2>
        <ol className="grid gap-6 sm:grid-cols-3">
          {steps.map(({ title, description }, index) => (
            <li key={title} className="flex flex-col gap-2">
              <span
                aria-hidden="true"
                className="flex size-8 items-center justify-center rounded-full bg-cranberry-600 text-sm font-semibold text-snow"
              >
                {index + 1}
              </span>
              <h3 className="font-semibold text-pine-950">{title}</h3>
              <p className="text-pine-800">{description}</p>
            </li>
          ))}
        </ol>
      </section>

      <HealthStatus />
    </div>
  )
}
