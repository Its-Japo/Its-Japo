import { Code2, Cloud, Brain, ShieldCheck } from "lucide-react";
import type { ReactNode } from "react";
import { aboutMe, personalInfo } from "../data/portfolioData";
import { Section } from "./Section";
import { revealOrder } from "../hooks/useReveal";

const iconMap: Record<string, ReactNode> = {
  "Full Stack Development": <Code2 size={20} aria-hidden />,
  "Cloud Architecture": <Cloud size={20} aria-hidden />,
  "AI & Machine Learning": <Brain size={20} aria-hidden />,
  "Secure System Design": <ShieldCheck size={20} aria-hidden />,
};

export function About() {
  return (
    <Section id="about" title="A bit about me">
      <div className="grid lg:grid-cols-[1.4fr_1fr] gap-12 lg:gap-20">
        <div className="space-y-6 text-lg sm:text-xl leading-relaxed text-bone/90 max-w-[62ch]">
          {aboutMe.paragraphs.map((p, i) => (
            <p key={p.slice(0, 24)} data-reveal style={revealOrder(i + 1)}>
              {p}
            </p>
          ))}
        </div>

        <aside data-reveal style={revealOrder(2)} className="space-y-10">
          <div>
            <h3 className="text-sm font-semibold text-dust mb-4">What I spend my time on</h3>
            <ul className="space-y-3">
              {aboutMe.highlights.map((h) => (
                <li key={h} className="flex items-center gap-3 text-bone">
                  <span className="text-ember">{iconMap[h] ?? <Code2 size={20} aria-hidden />}</span>
                  {h}
                </li>
              ))}
            </ul>
          </div>

          <dl className="grid grid-cols-2 gap-6">
            <div>
              <dt className="text-sm font-semibold text-dust">Based in</dt>
              <dd className="mt-1 text-bone">{personalInfo.location}</dd>
            </div>
            <div>
              <dt className="text-sm font-semibold text-dust">Timezone</dt>
              <dd className="mt-1 text-bone">{personalInfo.timezone}</dd>
            </div>
          </dl>

          {personalInfo.resumeUrl && (
            <a
              href={personalInfo.resumeUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center rounded-full border border-bone/30 px-6 py-3 font-semibold text-bone hover:border-ember hover:text-ember transition-colors"
            >
              Download my résumé
            </a>
          )}
          {personalInfo.resumeUrlEs && (
            <a
              href={personalInfo.resumeUrlEs}
              target="_blank"
              rel="noopener noreferrer"
              lang="es"
              className="ml-5 text-dust underline decoration-line hover:text-ember hover:decoration-ember transition-colors"
            >
              Versión en español
            </a>
          )}
        </aside>
      </div>
    </Section>
  );
}
