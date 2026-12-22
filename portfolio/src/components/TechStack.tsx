import { techStack } from "../data/portfolioData";
import { Section } from "./Section";
import { revealOrder } from "../hooks/useReveal";

const iconUrl = (icon: string) => `https://skillicons.dev/icons?i=${icon}`;

export function TechStack() {
  return (
    <Section
      id="skills"
      title="Tools I reach for"
      intro="The languages, frameworks, and services I've shipped real work with."
    >
      <div className="divide-y divide-line border-y border-line">
        {Object.entries(techStack).map(([key, category]) => (
          <div
            key={key}
            data-reveal
            style={revealOrder(1)}
            className="grid md:grid-cols-[14rem_1fr] gap-4 md:gap-10 py-8"
          >
            <h3 className="text-lg font-semibold text-bone">{category.title}</h3>
            <ul className="flex flex-wrap gap-2.5">
              {category.skills.map((skill) => (
                <li
                  key={skill.name}
                  className="inline-flex items-center gap-2 rounded-full bg-ink-2 py-1.5 pl-1.5 pr-4 text-sm text-bone"
                >
                  <img
                    src={iconUrl(skill.icon)}
                    alt=""
                    width={24}
                    height={24}
                    loading="lazy"
                    className="size-6 rounded-full"
                  />
                  {skill.name}
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </Section>
  );
}
