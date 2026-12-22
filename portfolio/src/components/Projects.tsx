import { useState } from "react";
import { ExternalLink, Github, ChevronLeft, ChevronRight, Images } from "lucide-react";
import { projects, techStack, type Project } from "../data/portfolioData";
import { Section } from "./Section";
import { Dialog } from "./Dialog";
import { revealOrder } from "../hooks/useReveal";

const techIconMap: Record<string, string> = {};
Object.values(techStack).forEach((category) =>
  category.skills.forEach((skill) => {
    techIconMap[skill.name.toLowerCase()] = skill.icon;
  })
);
const techIcon = (tech: string) => {
  const key = techIconMap[tech.toLowerCase()];
  return key ? `https://skillicons.dev/icons?i=${key}` : null;
};

const withProtocol = (url: string) => (/^https?:\/\//.test(url) ? url : `https://${url}`);

function ProjectThumb({
  project,
  onOpen,
  large,
  order,
}: {
  project: Project;
  onOpen: () => void;
  large?: boolean;
  order: number;
}) {
  const shots = 1 + (project.images?.length ?? 0);
  return (
    <button
      type="button"
      onClick={onOpen}
      data-reveal
      style={revealOrder(order)}
      className={`group flex w-full flex-col self-start text-left ${large ? "md:col-span-2 lg:row-span-2" : ""}`}
    >
      <div className="relative aspect-[16/10] overflow-hidden rounded-2xl bg-ink-2 ring-1 ring-line transition-[box-shadow] duration-300 group-hover:ring-2 group-hover:ring-magenta">
        <img
          src={project.image}
          alt=""
          loading="lazy"
          className="h-full w-full object-cover object-top transition-transform duration-700 ease-[var(--ease-out-expo)] group-hover:scale-[1.04]"
        />
        {shots > 1 && (
          <span className="absolute bottom-3 right-3 inline-flex items-center gap-1.5 rounded-full bg-void/80 px-3 py-1 text-xs font-medium text-bone">
            <Images size={14} aria-hidden /> {shots} screenshots
          </span>
        )}
      </div>
      <h3
        className={`mt-4 font-semibold text-bone group-hover:text-magenta transition-colors ${
          large ? "text-2xl sm:text-3xl" : "text-xl"
        }`}
      >
        {project.title}
      </h3>
      <p className={`mt-1.5 text-dust ${large ? "text-lg" : ""}`}>{project.description}</p>
      <p className="mt-3 text-sm text-dust/80">{project.technologies.join(", ")}</p>
    </button>
  );
}

function ProjectDetail({ project }: { project: Project }) {
  const shots = [project.image, ...(project.images ?? [])].filter(Boolean);
  const [i, setI] = useState(0);
  const prev = () => setI((v) => (v - 1 + shots.length) % shots.length);
  const next = () => setI((v) => (v + 1) % shots.length);

  return (
    <div
      onKeyDown={(e) => {
        if (e.key === "ArrowLeft") prev();
        if (e.key === "ArrowRight") next();
      }}
    >
      <div className="relative aspect-video bg-void">
        <img
          src={shots[i]}
          alt={`${project.title}, screenshot ${i + 1} of ${shots.length}`}
          className="h-full w-full object-contain"
        />
        {shots.length > 1 && (
          <>
            <button
              type="button"
              onClick={prev}
              aria-label="Previous screenshot"
              className="absolute left-3 top-1/2 -translate-y-1/2 rounded-full bg-void/70 p-2 text-bone hover:text-magenta"
            >
              <ChevronLeft size={24} />
            </button>
            <button
              type="button"
              onClick={next}
              aria-label="Next screenshot"
              className="absolute right-3 top-1/2 -translate-y-1/2 rounded-full bg-void/70 p-2 text-bone hover:text-magenta"
            >
              <ChevronRight size={24} />
            </button>
          </>
        )}
      </div>

      {shots.length > 1 && (
        <div className="flex gap-2 overflow-x-auto px-6 pt-4 sm:px-8">
          {shots.map((s, idx) => (
            <button
              key={s}
              type="button"
              onClick={() => setI(idx)}
              aria-label={`Show screenshot ${idx + 1}`}
              aria-current={idx === i}
              className={`h-14 w-24 shrink-0 overflow-hidden rounded-lg ring-2 transition ${
                idx === i ? "ring-magenta" : "ring-transparent opacity-60 hover:opacity-100"
              }`}
            >
              <img src={s} alt="" className="h-full w-full object-cover object-top" />
            </button>
          ))}
        </div>
      )}

      <div className="p-6 sm:p-8">
        <h2 className="type-heading text-4xl text-bone">{project.title}</h2>
        <p className="mt-5 text-lg leading-relaxed text-bone/90 max-w-[65ch]">{project.longDescription}</p>

        {project.greatestChallenge && (
          <div className="mt-6 max-w-[65ch]">
            <h3 className="text-sm font-semibold text-dust mb-2">The hardest part</h3>
            <p className="leading-relaxed text-bone/90">{project.greatestChallenge}</p>
          </div>
        )}

        <h3 className="mt-8 text-sm font-semibold text-dust mb-3">Built with</h3>
        <ul className="flex flex-wrap gap-2">
          {project.technologies.map((tech) => {
            const icon = techIcon(tech);
            return (
              <li
                key={tech}
                className={`inline-flex items-center gap-2 rounded-full bg-ink-2 py-1.5 text-sm ${icon ? "pl-1.5 pr-4" : "px-4"}`}
              >
                {icon && <img src={icon} alt="" className="size-6 rounded-full" />}
                {tech}
              </li>
            );
          })}
        </ul>

        {(project.liveUrl || project.githubUrl) && (
          <div className="mt-8 flex flex-wrap gap-3">
            {project.liveUrl && (
              <a
                href={withProtocol(project.liveUrl)}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 rounded-full bg-magenta px-6 py-3 font-semibold text-void hover:bg-ember transition-colors"
              >
                <ExternalLink size={18} aria-hidden /> Visit the live site
              </a>
            )}
            {project.githubUrl && (
              <a
                href={project.githubUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 rounded-full border border-bone/30 px-6 py-3 font-semibold hover:border-ember hover:text-ember transition-colors"
              >
                <Github size={18} aria-hidden /> View the code
              </a>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export function Projects() {
  const [selected, setSelected] = useState<Project | null>(null);

  return (
    <Section
      id="projects"
      title="Things I've built"
      intro="A few projects from work and from my own time. Open any of them to see more screenshots and how it was made."
    >
      <div className="grid gap-x-8 gap-y-14 md:grid-cols-2 lg:grid-cols-3">
        {projects.map((project, idx) => (
          <ProjectThumb
            key={project.id}
            project={project}
            large={idx === 0}
            order={idx === 0 ? 0 : (idx - 1) % 3}
            onOpen={() => setSelected(project)}
          />
        ))}
      </div>

      <Dialog open={selected !== null} onClose={() => setSelected(null)} label={selected?.title ?? "Project"}>
        {selected && <ProjectDetail key={selected.id} project={selected} />}
      </Dialog>
    </Section>
  );
}
