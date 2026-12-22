import { Github, Linkedin, Mail } from "lucide-react";
import { personalInfo } from "../data/portfolioData";

export function Footer() {
  return (
    <footer className="relative z-10 border-t border-line px-4 sm:px-6 py-10">
      <div className="mx-auto max-w-7xl flex flex-col sm:flex-row items-center justify-between gap-6 text-dust">
        <p>
          © {new Date().getFullYear()} {personalInfo.name}. Made in Guatemala.
        </p>
        <div className="flex items-center gap-5">
          {personalInfo.social.github && (
            <a href={personalInfo.social.github} target="_blank" rel="noopener noreferrer" aria-label="GitHub" className="hover:text-bone transition-colors">
              <Github size={20} />
            </a>
          )}
          {personalInfo.social.linkedin && (
            <a href={personalInfo.social.linkedin} target="_blank" rel="noopener noreferrer" aria-label="LinkedIn" className="hover:text-bone transition-colors">
              <Linkedin size={20} />
            </a>
          )}
          <a href={`mailto:${personalInfo.email}`} aria-label="Email" className="hover:text-bone transition-colors">
            <Mail size={20} />
          </a>
        </div>
      </div>
    </footer>
  );
}
