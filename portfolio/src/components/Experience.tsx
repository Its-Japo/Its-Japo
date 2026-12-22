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
                  <div className="mt-4 inline-flex h-16 items-center rounded-xl bg-bone px-4">
                    <img src={exp.logo} alt={exp.company} className="max-h-10 w-auto max-w-[160px] object-contain" />
                  </div>
                )}
              </div>
              <div className="max-w-[65ch]">
                <h3 className="text-2xl sm:text-3xl font-semibold text-bone">{exp.position}</h3>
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
                <p className="mt-5 text-sm text-dust/80">{exp.technologies.join(", ")}</p>
              </div>
            </div>
          </li>
        ))}
      </ol>
    </Section>
  );
}
