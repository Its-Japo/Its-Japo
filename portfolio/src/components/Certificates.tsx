import { useState } from "react";
import { ChevronLeft, ChevronRight, Download } from "lucide-react";
import { certificates } from "../data/portfolioData";
import { Section } from "./Section";
import { Dialog } from "./Dialog";
import { revealOrder } from "../hooks/useReveal";

export function Certificates() {
  const [selected, setSelected] = useState<number | null>(null);

  if (certificates.length === 0) return null;

  const count = certificates.length;
  const prev = () => setSelected((v) => (v === null ? v : (v - 1 + count) % count));
  const next = () => setSelected((v) => (v === null ? v : (v + 1) % count));
  const cert = selected !== null ? certificates[selected] : null;

  return (
    <Section
      id="certificates"
      title="Certificates"
      intro="Courses and programs I've finished along the way. Click one to read the full certificate."
    >
      <ul className="grid gap-x-8 gap-y-12 sm:grid-cols-2 lg:grid-cols-3">
        {certificates.map((c, idx) => (
          <li key={c.id} data-reveal style={revealOrder(idx % 3)}>
            <button type="button" onClick={() => setSelected(idx)} className="group flex w-full flex-col text-left">
              <div className="relative aspect-[4/3] overflow-hidden rounded-2xl bg-bone p-3 ring-1 ring-line transition-[box-shadow] duration-300 group-hover:ring-2 group-hover:ring-ember">
                {c.thumbnail ? (
                  <img
                    src={c.thumbnail}
                    alt=""
                    loading="lazy"
                    className="h-full w-full rounded-lg object-cover object-top transition-transform duration-700 ease-[var(--ease-out-expo)] group-hover:scale-[1.03]"
                  />
                ) : (
                  <div className="grid h-full place-items-center text-void font-semibold">{c.title}</div>
                )}
              </div>
              <h3 className="mt-4 text-xl font-semibold text-bone group-hover:text-ember transition-colors">
                {c.title}
              </h3>
              <p className="mt-1 text-dust">
                {c.issuer}
                {c.date && <span className="text-dust/70">, {c.date}</span>}
              </p>
            </button>
          </li>
        ))}
      </ul>

      <Dialog
        open={cert !== null}
        onClose={() => setSelected(null)}
        label={cert?.title ?? "Certificate"}
        onKeyDown={(e) => {
          if (e.key === "ArrowLeft") prev();
          if (e.key === "ArrowRight") next();
        }}
      >
        {cert && (
          <div>
            <div className="p-6 pr-16 sm:p-8 sm:pr-20">
              <h2 className="type-heading text-3xl sm:text-4xl">{cert.title}</h2>
              <p className="mt-2 text-dust">
                {cert.issuer}
                {cert.date && `, ${cert.date}`}
              </p>
            </div>
            <div className="relative aspect-[4/3] bg-bone">
              <iframe
                key={cert.file}
                src={`${cert.file}#toolbar=0&navpanes=0&view=Fit`}
                className="absolute inset-0 h-full w-full"
                title={cert.title}
              />
            </div>
            <div className="flex flex-wrap items-center justify-between gap-4 p-6 sm:px-8">
              <a
                href={cert.file}
                download
                className="inline-flex items-center gap-2 rounded-full border border-bone/30 px-5 py-2.5 font-semibold hover:border-ember hover:text-ember transition-colors"
              >
                <Download size={18} aria-hidden /> Download PDF
              </a>
              {count > 1 && (
                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={prev}
                    aria-label="Previous certificate"
                    className="rounded-full bg-ink-2 p-2.5 hover:text-magenta transition-colors"
                  >
                    <ChevronLeft size={22} />
                  </button>
                  <span className="min-w-12 text-center text-sm text-dust tabular-nums">
                    {(selected ?? 0) + 1} of {count}
                  </span>
                  <button
                    type="button"
                    onClick={next}
                    aria-label="Next certificate"
                    className="rounded-full bg-ink-2 p-2.5 hover:text-magenta transition-colors"
                  >
                    <ChevronRight size={22} />
                  </button>
                </div>
              )}
            </div>
          </div>
        )}
      </Dialog>
    </Section>
  );
}
