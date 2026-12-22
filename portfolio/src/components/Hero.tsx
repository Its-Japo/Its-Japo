import { Github, Linkedin, Mail, FileDown } from "lucide-react";
import { personalInfo } from "../data/portfolioData";
import { PortraitBlob } from "./PortraitBlob";

export function Hero() {
  return (
    <section className="relative z-10 min-h-[100svh] flex items-center pt-24 pb-16 px-4 sm:px-6">
      <div className="mx-auto w-full max-w-7xl grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
        {/* Left half: portrait */}
        <div className="hero-photo mx-auto w-full max-w-[352px] sm:max-w-[416px] lg:max-w-[496px]">
          <PortraitBlob src={personalInfo.avatar} alt={`Portrait of ${personalInfo.name}`} />
        </div>

        {/* Right half: introduction */}
        <div className="max-w-xl">
          <h1
            className="hero-line type-display uppercase text-[clamp(4rem,13vw,6rem)] lg:text-[clamp(4.5rem,7.5vw,7rem)]"
            style={{ animationDelay: "200ms" }}
          >
            <span className="block text-bone">{personalInfo.firstName}</span>
            <span className="block text-bone">{personalInfo.lastName}</span>
          </h1>

          <p
            className="hero-line mt-6 text-xl sm:text-2xl font-medium text-bone"
            style={{ animationDelay: "350ms" }}
          >
            {personalInfo.profession} in {personalInfo.location.split(",")[0]}
          </p>

          <p
            className="hero-line mt-4 text-lg leading-relaxed text-dust max-w-[52ch]"
            style={{ animationDelay: "450ms" }}
          >
            {personalInfo.intro}
          </p>

          <div
            className="hero-line mt-10 flex flex-wrap items-center gap-3"
            style={{ animationDelay: "550ms" }}
          >
            <a
              href="#projects"
              className="inline-flex items-center rounded-full bg-magenta px-7 py-3.5 font-semibold text-void transition-colors hover:bg-ember"
            >
              See my work
            </a>
            <a
              href="#contact"
              className="inline-flex items-center rounded-full border border-bone/30 px-7 py-3.5 font-semibold text-bone transition-colors hover:border-ember hover:text-ember"
            >
              Write to me
            </a>
          </div>

          <div
            className="hero-line mt-10 flex flex-wrap items-center gap-x-6 gap-y-3 text-dust"
            style={{ animationDelay: "650ms" }}
          >
            {personalInfo.social.github && (
              <a
                href={personalInfo.social.github}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 hover:text-bone transition-colors"
              >
                <Github size={18} aria-hidden /> GitHub
              </a>
            )}
            {personalInfo.social.linkedin && (
              <a
                href={personalInfo.social.linkedin}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 hover:text-bone transition-colors"
              >
                <Linkedin size={18} aria-hidden /> LinkedIn
              </a>
            )}
            <a
              href={`mailto:${personalInfo.email}`}
              className="inline-flex items-center gap-2 hover:text-bone transition-colors"
            >
              <Mail size={18} aria-hidden /> Email
            </a>
            {personalInfo.resumeUrl && (
              <a
                href={personalInfo.resumeUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 hover:text-bone transition-colors"
              >
                <FileDown size={18} aria-hidden /> Résumé
              </a>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
