import type { ReactNode } from "react";
import { revealOrder } from "../hooks/useReveal";

interface SectionProps {
  id: string;
  title: string;
  intro?: ReactNode;
  children: ReactNode;
}

/** Shared section shell: left-aligned heading, optional intro, content. */
export function Section({ id, title, intro, children }: SectionProps) {
  return (
    <section
      id={id}
      aria-labelledby={`${id}-title`}
      className="relative z-10 scroll-mt-20 px-4 sm:px-6 py-20 md:py-28"
    >
      <div className="mx-auto max-w-7xl">
        <header className="mb-12 md:mb-16 max-w-3xl">
          <h2
            data-reveal
            id={`${id}-title`}
            className="type-heading text-[clamp(2.75rem,6vw,4.5rem)] text-bone"
          >
            {title}
          </h2>
          {intro && (
            <p data-reveal style={revealOrder(1)} className="mt-5 text-lg leading-relaxed text-dust max-w-[60ch]">
              {intro}
            </p>
          )}
        </header>
        {children}
      </div>
    </section>
  );
}
