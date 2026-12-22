import { experiences } from "../data/portfolioData";
import { Section } from "./Section";
import { revealOrder } from "../hooks/useReveal";

export function Experience() {
  return (
    <Section id="experience" title="Where I've worked">
      <ol className="relative border-l-2 border-line ml-2 space-y-16">
        {experiences.map((exp, idx) => (
          <li key={exp.id} data-reveal style={revealOrder(1)} className="relative pl-8 sm:pl-12">
            <span
              aria-hidden
              className={`absolute -left-[9px] top-2 size-4 rounded-full ring-4 ring-void ${
                idx === 0 ? "bg-magenta" : "bg-ember"
              }`}
            />
            <div className="grid lg:grid-cols-[16rem_1fr] gap-6 lg:gap-12">
              <div>
                <p className="text-sm font-semibold text-dust tabular-nums">
                  {exp.startDate} to {exp.endDate}
                </p>
                {exp.logo && (
                  <div className="mt-4 inline-flex h-16 items-center gap-3 rounded-2xl bg-ink-2 px-5 ring-1 ring-line">
                    <img
                      src={exp.logo}
                      alt={exp.logoText ? "" : exp.company}
                      className={`w-auto object-contain ${exp.logoText ? "h-8" : "max-h-9 max-w-[150px]"}`}
                    />
                    {exp.logoText && (
                      <span className="text-lg font-bold tracking-tight text-bone">{exp.logoText}</span>
                    )}
                  </div>
                )}
              </div>
              <div className="max-w-[65ch]">
                <h3 className="text-2xl sm:text-3xl font-semibold text-bone">
                  {exp.position}
                  {exp.type && (
                    <span className="ml-3 align-middle rounded-full bg-magenta/15 px-3 py-1 text-sm font-medium text-magenta">
                      {exp.type}
                    </span>
                  )}
                </h3>
                <p className="mt-1 text-lg text-dust">
                  {exp.company}, {exp.location}
                </p>
                <p className="mt-5 text-lg leading-relaxed text-bone/90">{exp.description}</p>
                {exp.achievements.length > 0 && (
                  <ul className="mt-4 space-y-2 list-disc pl-5 marker:text-ember text-bone/90">
                    {exp.achievements.map((a) => (
                      <li key={a}>{a}</li>
                    ))}
                  </ul>
                )}
                {exp.technologies.length > 0 && (
                  <p className="mt-5 text-sm text-dust/80">{exp.technologies.join(", ")}</p>
                )}
              </div>
            </div>
          </li>
        ))}
      </ol>
    </Section>
  );
}
